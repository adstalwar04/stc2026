"""Shared helpers for the Brightside hook scripts. Standard library only.

VS Code sends one JSON object on stdin. The tool_input shape differs per tool and
is not a stable API, so these helpers search it for file paths instead of
assuming a field name.
"""
import json
import os
import re
import sys

EDIT_TOOL = re.compile(r"edit|create|replace|insert|write|delete|patch", re.I)


def read_event():
    try:
        return json.load(sys.stdin)
    except Exception:
        return {}


def _strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _strings(v)


def candidate_paths(event):
    """Short, single-line strings in tool_input: likely file paths, not file content."""
    base = event.get("cwd") or os.getcwd()
    for s in _strings(event.get("tool_input")):
        if "\n" in s or len(s) > 400 or not s.strip():
            continue
        if s.startswith("file://"):
            s = s[7:]
        yield s if os.path.isabs(s) else os.path.join(base, s)


def norm(path):
    return path.replace("\\", "/")


def find_terms_file(event):
    here = os.path.dirname(os.path.abspath(__file__))
    base = event.get("cwd") or os.getcwd()
    for p in (
        os.path.join(base, ".github", "hooks", "terms.json"),
        os.path.join(here, "terms.json"),
        os.path.join(here, "..", "terms.json"),
    ):
        if os.path.isfile(p):
            return p
    return None
