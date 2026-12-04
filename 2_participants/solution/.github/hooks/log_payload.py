#!/usr/bin/env python3
"""Debug hook: append what VS Code sends to .github/hooks/payload.log.

Use it once to see the real tool names and tool_input fields on your VS Code version.
"""
import json
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooklib  # noqa: E402

event = hooklib.read_event()
line = {
    "time": datetime.now().isoformat(timespec="seconds"),
    "event": event.get("hook_event_name"),
    "tool": event.get("tool_name"),
    "input_keys": sorted((event.get("tool_input") or {}).keys()) if isinstance(event.get("tool_input"), dict) else None,
}
log = os.path.join(os.path.dirname(os.path.abspath(__file__)), "payload.log")
with open(log, "a", encoding="utf-8") as f:
    f.write(json.dumps(line) + "\n")
sys.exit(0)
