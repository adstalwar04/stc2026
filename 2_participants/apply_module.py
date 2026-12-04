#!/usr/bin/env python3
"""Express mode: copy one module's finished files into your workspace.

Run from the 2_participants folder:
    python3 apply_module.py 1            # macOS / Linux
    python apply_module.py 1             # Windows
    python3 apply_module.py 1 --target path/to/other_workspace

Modules: 1 instructions, 2 skill, 3 agents, 4 local MCP server, 4a Atlassian MCP, 5 hooks.
It never overwrites a file you already changed: it skips it and tells you.
It writes the Python command your machine needs into mcp.json and hooks.json.
"""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOLUTION = os.path.join(HERE, "solution")

MODULES = {
    "1": [".github/copilot-instructions.md", ".github/instructions"],
    "2": [".github/skills"],
    "3": [".github/agents"],
    "4": ["tools", ".vscode/mcp.json", ".github/hooks/terms.json"],
    "5": [".github/hooks"],
    "4a": [],  # merges the Atlassian server into .vscode/mcp.json
}

ATLASSIAN = {"type": "http", "url": "https://mcp.atlassian.com/v2/mcp"}


def python_cmd():
    for cmd in (["python3"], ["python"], ["py", "-3"]):
        if shutil.which(cmd[0]):
            try:
                out = subprocess.run(cmd + ["--version"], capture_output=True, text=True, timeout=15)
                if out.returncode == 0 and (out.stdout + out.stderr).startswith("Python 3"):
                    return cmd
            except Exception:
                pass
    return ["python3"]


def copy_file(src, dst, target):
    shown = os.path.relpath(dst, target)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(dst):
        with open(src, "rb") as a, open(dst, "rb") as b:
            same = a.read() == b.read()
        print(f"  skipped {shown} ({'already there' if same else 'differs from the solution copy; delete it to replace'})")
        return
    shutil.copy2(src, dst)
    print(f"  wrote {shown}")


def copy_item(rel, target):
    src = os.path.join(SOLUTION, rel)
    if os.path.isdir(src):
        for root, dirs, files in os.walk(src):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for name in files:
                if name.endswith((".mine", ".pyc")) or name == "payload.log":
                    continue
                path = os.path.join(root, name)
                copy_file(path, os.path.join(target, os.path.relpath(path, SOLUTION)), target)
    else:
        copy_file(src, os.path.join(target, rel), target)


def set_python(target, cmd):
    """Point mcp.json and hooks.json at this machine's Python."""
    on_win = platform.system() == "Windows"
    mcp = os.path.join(target, ".vscode", "mcp.json")
    if os.path.isfile(mcp):
        data = json.load(open(mcp, encoding="utf-8"))
        for server in data.get("servers", {}).values():
            if server.get("command") in ("python3", "python", "py"):
                server["args"] = [a for a in server.get("args", []) if a != "-3"]
                server["command"] = cmd[0]
                if len(cmd) > 1:
                    server["args"] = cmd[1:] + server["args"]
        json.dump(data, open(mcp, "w", encoding="utf-8"), indent=2)
    hooks_dir = os.path.join(target, ".github", "hooks")
    if os.path.isdir(hooks_dir):
        for name in os.listdir(hooks_dir):
            if not name.endswith(".json") and not name.endswith(".json.off"):
                continue
            path = os.path.join(hooks_dir, name)
            data = json.load(open(path, encoding="utf-8"))
            if "hooks" not in data:
                continue
            for entries in data["hooks"].values():
                for h in entries:
                    script = h["command"][h["command"].index(".github"):]
                    if on_win:
                        h["windows"] = " ".join(cmd) + " " + script
                    else:
                        h["command"] = " ".join(cmd) + " " + script
            json.dump(data, open(path, "w", encoding="utf-8"), indent=2)


def add_atlassian(target):
    path = os.path.join(target, ".vscode", "mcp.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = json.load(open(path, encoding="utf-8")) if os.path.isfile(path) else {}
    servers = data.setdefault("servers", {})
    if "atlassian" in servers:
        print("  skipped .vscode/mcp.json (atlassian already there)")
        return
    servers["atlassian"] = ATLASSIAN
    json.dump(data, open(path, "w", encoding="utf-8"), indent=2)
    print("  added atlassian to .vscode/mcp.json")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("module", choices=list(MODULES))
    ap.add_argument("--target", default=os.path.join(HERE, "brightside_workspace"))
    args = ap.parse_args()
    target = os.path.abspath(args.target)
    if not os.path.isdir(target):
        sys.exit(f"Workspace folder not found: {target}")
    print(f"Module {args.module} -> {target}")
    for rel in MODULES[args.module]:
        copy_item(rel, target)
    if args.module == "4a":
        add_atlassian(target)
    set_python(target, python_cmd())
    print("Done. In VS Code, start a new chat so it picks up the new files.")


if __name__ == "__main__":
    main()
