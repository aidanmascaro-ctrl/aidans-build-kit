#!/usr/bin/env python3
"""Install, update, check or remove the build kit, in Claude Code or in OpenAI Codex.
On Windows, type `python` where this says `python3`.

    python3 install.py                     install or update in Claude Code (safe to run again)
    python3 install.py --for codex         the same, in OpenAI Codex
    python3 install.py --handoff-at 300000 a later handoff point, for 1M-token windows (Claude Code only)
    python3 install.py --check             run the tests and check what's installed
    python3 install.py --uninstall         remove everything this script added

Add `--for codex` to --check and --uninstall too, if that's where you installed it.

What it touches:
                    Claude Code                   Codex
  three skills      ~/.claude/skills/             ~/.agents/skills/            (each marked with a .build-kit file)
  four helpers      ~/.claude/agents/             ~/.codex/agents/             (each with a marker line)
  guard scripts     ~/.claude/hooks/build-kit/    ~/.codex/hooks/build-kit/
  guard entries     ~/.claude/settings.json       ~/.codex/hooks.json          (backed up first)

It never overwrites a skill or helper you already had under the same name, and it only ever edits or removes
its own entries in settings.json or hooks.json. Set CLAUDE_CONFIG_DIR or CODEX_HOME if yours live elsewhere.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time

KIT = pathlib.Path(__file__).resolve().parent
SKILLS = ["new-project", "hub-workflow", "unslop"]
HOOK_FILES = ["block-destructive.py", "block-secret-dumps.py", "block-secret-writes.py", "context-guard.py"]
AGENTS = ["finder", "checker", "clerk", "app-tester"]
MARKER = ".build-kit"
AGENT_MARKER = "<!-- installed by claude-build-kit -->"
DEFAULT_HANDOFF = 120_000
WINDOWS = os.name == "nt"
PY = "python" if WINDOWS else "python3"  # what to type, for messages
TOOLS = {"claude": "Claude Code", "codex": "Codex"}
TOOL = "claude"  # which one this run is for; main() sets it from --for


def home_dir() -> pathlib.Path:
    """The tool's own settings folder."""
    if TOOL == "codex":
        return pathlib.Path(os.environ.get("CODEX_HOME") or "~/.codex").expanduser()
    return pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or "~/.claude").expanduser()


def skills_dir() -> pathlib.Path:
    return pathlib.Path("~/.agents/skills").expanduser() if TOOL == "codex" else home_dir() / "skills"


def settings_file() -> pathlib.Path:
    return home_dir() / ("hooks.json" if TOOL == "codex" else "settings.json")


def hook_dir() -> pathlib.Path:
    return home_dir() / "hooks" / "build-kit"


def hook_files() -> list[str]:
    return HOOK_FILES + (["codex-adapter.py"] if TOOL == "codex" else [])


def agent_file(name: str) -> pathlib.Path:
    return home_dir() / "agents" / f"{name}.{'toml' if TOOL == 'codex' else 'md'}"


def agent_text(name: str) -> str:
    """The helper's file, in the tool's own format. The kit keeps one copy, written for Claude Code."""
    text = (KIT / "agents" / f"{name}.md").read_text(encoding="utf-8")
    if TOOL == "claude":
        return text
    _, head, body = text.split("---\n", 2)
    field = dict(re.findall(r"^(\w+): (.+)$", head, re.M))
    # No model: Codex's model names change often, so a helper uses the session's own.
    # A JSON string is also a valid TOML one, and  keeps the text readable.
    return (f"# {AGENT_MARKER}\n"
            f"name = {json.dumps(field['name'])}\n"
            f"description = {json.dumps(field['description'], ensure_ascii=False)}\n"
            f"model_reasoning_effort = {json.dumps(field['effort'])}\n"
            f"developer_instructions = '''\n{body.replace(AGENT_MARKER, '').strip()}\n'''\n")


def our_agent(path: pathlib.Path) -> bool:
    return path.exists() and AGENT_MARKER in path.read_text(encoding="utf-8", errors="replace")


def ours(hook: dict) -> bool:
    args = hook.get("args")
    words = [str(hook.get("command", ""))] + ([str(a) for a in args] if isinstance(args, list) else [])
    return any("hooks/build-kit/" in w.replace("\\", "/") for w in words)


def registrations(handoff_at: int) -> list[tuple[str, str | None, dict]]:
    """(event, matcher, how to run it) for every hook this kit adds."""
    def cmd(name, *args):
        script = str(hook_dir() / name)
        if WINDOWS and TOOL == "codex":
            # Codex hands this line to PowerShell or cmd. Only a plain first word works in both.
            return {"command": " ".join(["python", f'"{script}"', *args])}
        if WINDOWS:
            # Windows often has no `python3`, and the shell that runs hooks there may be Git Bash or
            # PowerShell, which quote differently. So no shell at all: Claude Code starts this exact
            # Python with these arguments ("exec form"). Re-running the installer after a Python
            # upgrade points it at the new one.
            return {"command": sys.executable, "args": [script, *args]}
        # `python3` from PATH survives Python upgrades; a pinned path (e.g. a Homebrew keg) can vanish
        # and silently switch the guards off.
        return {"command": " ".join(["python3", f'"{script}"', *args])}
    if TOOL == "codex":
        # Codex records a yes for each entry as it's written here, and asks again if it changes: keep it stable.
        return [
            # statusMessage is the name it shows on the screen that asks for that yes.
            ("PreToolUse", "^(Bash|apply_patch)$", {**cmd("codex-adapter.py"), "statusMessage": "Build Kit: safety guards"}),
            ("SessionStart", "^compact$", {**cmd("context-guard.py"), "statusMessage": "Build Kit: long-chat reminder"}),
        ]
    # On Windows, Claude Code may run commands with its PowerShell tool instead of Bash.
    return [
        ("PreToolUse", "Bash|PowerShell", cmd("block-secret-dumps.py")),
        ("PreToolUse", "Bash|PowerShell", cmd("block-destructive.py")),
        ("PreToolUse", "Write|Edit", cmd("block-secret-writes.py")),
        ("Stop", None, cmd("context-guard.py", "--handoff-at", str(handoff_at))),
        ("PostToolUse", None, cmd("context-guard.py", "--handoff-at", str(handoff_at))),
        ("PreCompact", None, cmd("context-guard.py")),
        ("SessionStart", "compact", cmd("context-guard.py")),
    ]


# ---------- settings.json (Codex: hooks.json) ----------

def load_settings(path: pathlib.Path) -> dict:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8") or "{}")  # Windows would guess another encoding
    except ValueError as e:
        sys.exit(f"Stopped: {path} isn't valid JSON ({e}). Nothing was changed. Fix it, then run again.")
    if not isinstance(data, dict):
        sys.exit(f"Stopped: {path} doesn't hold a JSON object. Nothing was changed.")
    return data


def without_ours(settings: dict) -> dict:
    """A copy of settings with every build-kit hook entry taken out, and nothing else changed."""
    hooks = settings.get("hooks")
    if not isinstance(hooks, dict):
        return dict(settings)
    kept = {}
    for event, groups in hooks.items():
        if not isinstance(groups, list):
            kept[event] = groups
            continue
        new_groups = []
        for g in groups:
            if not isinstance(g, dict) or not isinstance(g.get("hooks"), list):
                new_groups.append(g)
                continue
            inner = [h for h in g["hooks"] if not (isinstance(h, dict) and ours(h))]
            if inner:
                new_groups.append({**g, "hooks": inner})
        if new_groups:
            kept[event] = new_groups
    out = dict(settings)
    if kept:
        out["hooks"] = kept
    else:
        out.pop("hooks", None)
    return out


def with_ours(settings: dict, handoff_at: int) -> dict:
    out = without_ours(settings)
    hooks = dict(out.get("hooks") or {})
    for event, matcher, run in registrations(handoff_at):
        group = {"hooks": [{"type": "command", **run, "timeout": 10}]}
        if matcher:
            group = {"matcher": matcher, **group}
        hooks[event] = list(hooks.get(event, [])) + [group]
    out["hooks"] = hooks
    return out


def write_settings(path: pathlib.Path, new: dict) -> None:
    if path.exists():
        backup = path.with_name(f"{path.name}.bak-build-kit-{time.strftime('%Y%m%d-%H%M%S')}")
        shutil.copy2(path, backup)
        print(f"  backed up {path.name} to {backup.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(new, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)  # atomic, so a crash can't leave a half-written settings file


# ---------- actions ----------

def install(handoff_at: int) -> None:
    print(f"Installing the build kit for {TOOLS[TOOL]} into {home_dir()}")
    for name in SKILLS:
        dest = skills_dir() / name
        if dest.exists() and not (dest / MARKER).exists():
            print(f"  skipped skill {name}: you already have one with that name, so it was left alone")
            continue
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(KIT / "skills" / name, dest)
        (dest / MARKER).write_text(f"Installed by the build kit from {KIT}. Delete this folder to remove it.\n")
        print(f"  skill {name}")
    for name in AGENTS:
        dest = agent_file(name)
        if dest.exists() and not our_agent(dest):
            print(f"  skipped helper {name}: you already have one with that name, so it was left alone")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(agent_text(name), encoding="utf-8")
        print(f"  helper {name}")
    hook_dir().mkdir(parents=True, exist_ok=True)
    for name in hook_files():
        shutil.copy2(KIT / "hooks" / name, hook_dir() / name)
    print(f"  guards in {hook_dir()}")
    path = settings_file()
    current = load_settings(path)
    new = with_ours(current, handoff_at)
    if new != current:
        write_settings(path, new)
    if TOOL == "codex":
        print("  guards registered in hooks.json")
        if new == current:
            print("Done. If you've already said yes to the guards in Codex, they stay on.")
        else:
            print("Almost done. The guards are OFF until you say yes to them: open Codex in a terminal. It says")
            print("\"Hooks need review\". Pick \"Trust all and continue\". If it doesn't ask, type /hooks and press t.")
    else:
        print(f"  guards registered in settings.json (handoff point {handoff_at // 1000}k tokens)")
        print("Done. The guards switch on in your next Claude Code session.")


def uninstall() -> None:
    print(f"Removing the build kit for {TOOLS[TOOL]} from {home_dir()}")
    path = settings_file()
    current = load_settings(path)
    new = without_ours(current)
    if new != current:
        write_settings(path, new)
        print(f"  hook entries removed from {path.name}")
        if TOOL == "codex" and not new:
            path.unlink()  # hooks.json held nothing but ours
    for name in SKILLS:
        dest = skills_dir() / name
        if (dest / MARKER).exists():
            shutil.rmtree(dest)
            print(f"  skill {name} removed")
    for name in AGENTS:
        if our_agent(agent_file(name)):
            agent_file(name).unlink()
            print(f"  helper {name} removed")
    if hook_dir().exists():
        shutil.rmtree(hook_dir())
        print("  guards removed")
    print(f"Done. The kit's own copy is still in {KIT}; delete that folder too if you're finished with it.")


def check() -> bool:
    ok = True
    for test in sorted((KIT / "tests").glob("test_*.py")):
        r = subprocess.run([sys.executable, str(test)], capture_output=True, text=True)
        line = (r.stdout.strip().splitlines() or [r.stderr.strip()[-300:]])[-1]
        print(f"  {'ok  ' if r.returncode == 0 else 'FAIL'} {test.name}: {line}")
        ok &= r.returncode == 0
    for name in SKILLS:
        present = (skills_dir() / name / "SKILL.md").exists()
        print(f"  {'ok  ' if present else 'FAIL'} skill {name} {'installed' if present else 'missing'}")
        ok &= present
    for name in AGENTS:
        present = agent_file(name).exists()
        print(f"  {'ok  ' if present else 'FAIL'} helper {name} {'installed' if present else 'missing'}")
        ok &= present
    for name in hook_files():
        same = (hook_dir() / name).exists() and (hook_dir() / name).read_bytes() == (KIT / "hooks" / name).read_bytes()
        print(f"  {'ok  ' if same else 'FAIL'} guard {name} {'up to date' if same else 'missing or out of date'}")
        ok &= same
    hooks = load_settings(settings_file()).get("hooks") or {}
    found = sum(1 for groups in hooks.values() if isinstance(groups, list) for g in groups
                if isinstance(g, dict) for h in g.get("hooks") or [] if isinstance(h, dict) and ours(h))
    want = len(registrations(DEFAULT_HANDOFF))
    print(f"  {'ok  ' if found == want else 'FAIL'} {found} of {want} guard entries in {settings_file().name}")
    ok &= found == want
    print("All good." if ok else f"Something's wrong: run `{PY} install.py{'' if TOOL == 'claude' else ' --for ' + TOOL}` again, then this check.")
    return ok


def tokens(value: str) -> int:
    if not value.isdigit() or int(value) < 20_000:
        raise argparse.ArgumentTypeError("needs a number of tokens, at least 20000, e.g. --handoff-at 300000")
    return int(value)


def main(argv: list[str]) -> None:
    global TOOL
    # No abbreviations: a typo like --uninstal must stop, not guess.
    p = argparse.ArgumentParser(usage=__doc__, add_help=False, allow_abbrev=False)
    p.add_argument("-h", "--help", action="store_true")
    p.add_argument("--for", dest="tool", choices=TOOLS, default="claude")
    p.add_argument("--handoff-at", type=tokens)
    p.add_argument("--check", action="store_true")
    p.add_argument("--uninstall", action="store_true")
    a = p.parse_args(argv)
    TOOL = a.tool
    if a.help:
        print(__doc__)
    elif a.handoff_at and TOOL != "claude":
        sys.exit("--handoff-at is only for Claude Code: the long-chat guard can't read other tools' chats.")
    elif a.uninstall:
        uninstall()
    elif a.check:
        sys.exit(0 if check() else 1)
    else:
        install(a.handoff_at or DEFAULT_HANDOFF)


if __name__ == "__main__":
    main(sys.argv[1:])
