#!/usr/bin/env python3
"""PreToolUse hook: block edits to the source_material/ evidence folder.

Evidence is read-only. The agent may read it, never change it.
Reads pass through because the tool name must look like an edit tool.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooklib  # noqa: E402


def main():
    event = hooklib.read_event()
    if not hooklib.EDIT_TOOL.search(str(event.get("tool_name", ""))):
        sys.exit(0)
    for p in hooklib.candidate_paths(event):
        if "/source_material/" in hooklib.norm(p):
            print(json.dumps({
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": "source_material/ is read-only evidence. Edit docs/ instead.",
                }
            }))
            sys.exit(0)
    sys.exit(0)


if __name__ == "__main__":
    main()
