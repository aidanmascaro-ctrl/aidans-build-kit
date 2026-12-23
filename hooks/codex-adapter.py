#!/usr/bin/env python3
"""Runs the kit's guards inside OpenAI Codex. The guards decide; this only translates.

Codex sends hooks nearly the same JSON as Claude Code, with three differences:
  - It has no "ask": it reports an error and runs the command anyway. So "ask" becomes a refusal that
    says how the person can still do it themselves.
  - File edits arrive as one patch (`*** Add File: x`, then `+` lines), not as a path and its content.
  - On Windows, PowerShell commands are called "Bash" too.

Checked against Codex 0.180. Exit 0 always, unless a guard itself crashes: then Codex shows its error.
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PATCH_FILE = re.compile(r"\*\*\* (?:Add File|Update File|Move to): (.+)")


def added_text(patch: str) -> dict[str, str]:
    """{path: the lines a patch adds to it}. A moved file's lines are judged at its new path."""
    files: dict[str, list[str]] = {}
    current: list[str] = []
    for line in patch.splitlines():
        m = PATCH_FILE.match(line.strip())
        if m:
            current = files.setdefault(m.group(1).strip(), [])
        elif line.startswith("+"):
            current.append(line[1:])
    return {path: "\n".join(lines) for path, lines in files.items()}


def run_guard(name: str, payload: dict) -> dict | None:
    """The guard's decision, or None if it has nothing to say."""
    r = subprocess.run([sys.executable, str(HERE / name)], input=json.dumps(payload).encode(), capture_output=True)
    if r.returncode:
        sys.stderr.buffer.write(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)["hookSpecificOutput"] if r.stdout.strip() else None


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
    why = decide(payload)
    if why:
        json.dump({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                          "permissionDecisionReason": why}}, sys.stdout)


if __name__ == "__main__":
    main()
