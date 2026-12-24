#!/usr/bin/env python3
"""Runs the kit's guards inside OpenAI Codex. The guards decide; this only translates.

Codex sends hooks nearly the same JSON as Claude Code, with three differences:
  - It has no "ask": it reports an error and runs the command anyway. So "ask" becomes a refusal that
    says how the person can still do it themselves.
  - File edits arrive as one patch (`*** Add File: x`, then `+` lines), not as a path and its content.
  - On Windows, PowerShell commands are called "Bash" too.

Checked against Codex 0.180, which runs the command if a hook crashes or takes too long. So a guard that breaks
is a refusal here, and all of them run inside this one process, however many files a patch has. Exit 0 always.
"""
from __future__ import annotations

import contextlib
import functools
import importlib.util
import io
import json
import os
import pathlib
import re
import sys
import types

HERE = pathlib.Path(__file__).resolve().parent
PATCH_FILE = re.compile(r"\*\*\* (?:Add File|Update File|Move to): (.+)")


def added_text(patch: str) -> dict[str, str]:
    """{path: the lines a patch adds to it}. A moved file's lines are judged at its new path."""
    files: dict[str, list[str]] = {}
    current: list[list[str]] = []  # the files the next lines belong to
    for line in patch.splitlines():
        m = PATCH_FILE.match(line.strip())
        if m:
            lines = files.setdefault(m.group(1).strip(), [])
            # Indented, it may only be quoted text inside the file before it: judge what follows as both.
            current = current + [lines] if line[0].isspace() else [lines]
        elif line.startswith("+"):
            for lines in current:
                lines.append(line[1:])
    return {path: "\n".join(lines) for path, lines in files.items()}


@functools.lru_cache(maxsize=None)
def load(name: str) -> types.ModuleType:
    spec = importlib.util.spec_from_file_location(name[:-3].replace("-", "_"), HERE / name)
    guard = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(guard)
    return guard


def run_guard(name: str, payload: dict) -> dict | None:
    """The guard's decision, or None if it has nothing to say."""
    guard, out, stdin = load(name), io.StringIO(), sys.stdin
    sys.stdin = types.SimpleNamespace(buffer=io.BytesIO(json.dumps(payload).encode()))
    try:
        with contextlib.redirect_stdout(out), contextlib.suppress(SystemExit):
            guard.main()
    finally:
        sys.stdin = stdin
    return json.loads(out.getvalue())["hookSpecificOutput"] if out.getvalue().strip() else None


def decide(payload: dict, windows: bool = os.name == "nt") -> str | None:
    """Why this tool call must not run, or None."""
    text = (payload.get("tool_input") or {}).get("command")
    if not isinstance(text, str):
        return None
    jobs = []
    if payload.get("tool_name") != "apply_patch":
        shell = {**payload, "tool_name": "PowerShell" if windows else "Bash"}
        jobs += [("block-secret-dumps.py", shell), ("block-destructive.py", shell)]
    if "*** Begin Patch" in text:  # the patch tool, or `apply_patch <<EOF` typed as a command
        jobs += [("block-secret-writes.py", {"tool_input": {"file_path": path, "content": content}})
                 for path, content in added_text(text).items()]
    for name, job in jobs:
        found = run_guard(name, job)
        if not found:
            continue
        why = found["permissionDecisionReason"]
        if found["permissionDecision"] == "ask":
            why = why.replace("Approve only if that's intended.", "").rstrip() + (
                " It was stopped, because Codex can't ask here. Tell the user what it would do. If they want it, "
                "they can run it themselves in a terminal. Don't look for another way to do it.")
        return why
    return None


def main() -> None:
    try:
        payload = json.load(sys.stdin.buffer)  # bytes, so Windows' default text encoding can't garble it
    except ValueError:
        sys.exit(0)
    try:
        why = decide(payload)
    except Exception as e:
        why = (f"The build kit's guard broke ({type(e).__name__}: {e}), so nothing can be checked and this was stopped. "
               "Tell the user. Running the kit's installer again in a terminal usually repairs it: "
               "install.py --for codex, in the build kit's folder.")
    if why:
        json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                          "permissionDecisionReason": why}}, sys.stdout)


if __name__ == "__main__":
    main()
