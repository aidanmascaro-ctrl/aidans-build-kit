#!/usr/bin/env python3
"""Self-check for hooks/codex-adapter.py. Run: python3 tests/test_codex_adapter.py

Sends it the JSON Codex sends and checks the answer. Codex runs the command when it gets an answer it doesn't
support, so every refusal must be exactly "deny", never "ask".
"""
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

HOOK = pathlib.Path(__file__).resolve().parent.parent / "hooks" / "codex-adapter.py"
spec = importlib.util.spec_from_file_location("codex_adapter", HOOK)
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)

KEY = "sk-" + "a1B2" * 10  # built here, so this file holds nothing secret-shaped


def patch(*lines):
    return "\n".join(["*** Begin Patch", *lines, "*** End Patch"])


def call(command, tool="Bash", hook=HOOK):
    payload = {"session_id": "s", "transcript_path": None, "cwd": "/work/project", "hook_event_name": "PreToolUse",
               "model": "m", "turn_id": "t", "tool_name": tool, "tool_use_id": "u", "tool_input": {"command": command}}
    r = subprocess.run([sys.executable, str(hook)], input=json.dumps(payload).encode(), capture_output=True)
    assert r.returncode == 0, r.stderr
    if not r.stdout:
        return None
    out = json.loads(r.stdout)
    assert set(out) == {"hookSpecificOutput"}, out
    out = out["hookSpecificOutput"]
    assert out["hookEventName"] == "PreToolUse" and out["permissionDecision"] == "deny", out
    return out["permissionDecisionReason"]


BLOCK = [
    ("rm -rf ~", "Bash", "home or system folder"),
    ("git push --force", "Bash", "Codex can't ask here"),        # "ask" in Claude Code
    ("git reset --hard", "Bash", "Codex can't ask here"),
    ("cat .env", "Bash", "credentials file"),
    (patch("*** Add File: src/config.js", f'+const key = "{KEY}"'), "apply_patch", "src/config.js"),
    (patch("*** Update File: a.py", "@@", "-x = 1", f'+x = "{KEY}"'), "apply_patch", "a.py"),
    (patch("*** Add File: ok.txt", "+fine", "*** Add File: notes.md", f"+{KEY}"), "apply_patch", "notes.md"),
    (patch("*** Update File: .env", "*** Move to: public.js", "@@", f"+{KEY}"), "apply_patch", "public.js"),
    # A header quoted inside a file isn't a new file: the key still lands in guide.md.
    (patch("*** Update File: guide.md", "@@", " *** Add File: .env", f"+{KEY}"), "apply_patch", "guide.md"),
    ("apply_patch <<'EOF'\n" + patch("*** Add File: b.js", f"+{KEY}") + "\nEOF", "Bash", "b.js"),
]
ALLOW = [
    ("git status", "Bash"),
    ("rm -rf node_modules", "Bash"),
    ("git push", "Bash"),
    (patch("*** Add File: .env", f"+API_KEY={KEY}"), "apply_patch"),                   # where a key belongs
    (patch("*** Update File: a.py", "@@", f'-x = "{KEY}"', "+x = 1"), "apply_patch"),  # taking one out
    (patch("*** Add File: clean.sh", "+rm -rf ~"), "apply_patch"),                     # a file's text isn't a command
    (patch("*** Delete File: old.txt"), "apply_patch"),
    ({"not": "a string"}, "apply_patch"),
]
for command, tool, words in BLOCK:
    why = call(command, tool)
    assert why and words in why, (command, why)
    assert "Approve only" not in why, why
    assert KEY not in why, "the reason must not repeat the secret"
for command, tool in ALLOW:
    assert call(command, tool) is None, (command, call(command, tool))

# Codex on Windows calls its PowerShell commands "Bash".
ps = {"tool_name": "Bash", "cwd": "C:\\work", "tool_input": {"command": "Remove-Item -Recurse -Force C:\\Users"}}
assert "home or system folder" in adapter.decide(ps, windows=True)

# Codex gives a hook 10 seconds, then runs the command unchecked. A big patch must stay far from that.
start = time.monotonic()
big = [line for i in range(500) for line in (f"*** Add File: f{i}.txt", "+fine")]
assert "last.js" in call(patch(*big, "*** Add File: last.js", f"+{KEY}"), "apply_patch")
assert time.monotonic() - start < 5, "too slow for Codex's time limit"

# A broken or missing guard must stop the command, never wave it through.
with tempfile.TemporaryDirectory() as d:
    for name in ("codex-adapter.py", "block-destructive.py", "block-secret-dumps.py", "block-secret-writes.py"):
        shutil.copy(HOOK.parent / name, d)
    broken = pathlib.Path(d) / "block-secret-dumps.py"
    for damage in (lambda: broken.write_text("raise RuntimeError('broken')"), broken.unlink):
        damage()
        assert "guard broke" in call("git status", hook=pathlib.Path(d) / "codex-adapter.py")

r = subprocess.run([sys.executable, str(HOOK)], input=b"not json", capture_output=True)
assert (r.returncode, r.stdout) == (0, b""), r

print(f"PASS: {len(BLOCK)} blocked, {len(ALLOW)} allowed, never 'ask', Windows commands, big patch, broken guard, bad input")
