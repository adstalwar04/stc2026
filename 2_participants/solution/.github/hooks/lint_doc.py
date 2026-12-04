#!/usr/bin/env python3
"""PostToolUse hook: lint a Brightside doc page right after the agent edits it.

Exit 0 = clean. Exit 2 = send stderr back to the agent so it fixes the page.
Checks the editorial rules: sentence-case headings, passive voice, sentences over
25 words, and retired terms listed in terms.json.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hooklib  # noqa: E402

MAX_WORDS = 25
PASSIVE = re.compile(r"\b(?:is|are|was|were|been|being|be)\s+(?:\w+ly\s+)?\w+(?:ed|en)\b", re.I)


def is_doc_page(path):
    p = hooklib.norm(path)
    return p.endswith(".md") and "/docs/" in p and "/source_material/" not in p


def lint(path, terms):
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError:
        return []
    out, in_code = [], False
    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            words = m.group(2).split()
            caps = [w for w in words[1:] if w[:1].isupper() and not w.isupper()]
            if len(caps) >= 2:
                out.append(f"{path}:{n}: heading is Title Case; use sentence case: '{m.group(2)}'")
            continue
        if line.lstrip().startswith("|"):
            continue
        text = re.sub(r"[*_`]", "", line)
        text = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", text)
        for sentence in re.split(r"(?<=[.!?])\s+", text):
            if len(sentence.split()) > MAX_WORDS:
                out.append(f"{path}:{n}: sentence has {len(sentence.split())} words; limit is {MAX_WORDS}")
            if PASSIVE.search(sentence):
                out.append(f"{path}:{n}: possible passive voice: '{sentence.strip()[:60]}'")
        for old, new in terms.items():
            if old.lower() in text.lower():
                out.append(f"{path}:{n}: retired term '{old}'; use '{new}'")
    return out


def main():
    event = hooklib.read_event()
    terms = {}
    tf = hooklib.find_terms_file(event)
    if tf:
        try:
            terms = json.load(open(tf, encoding="utf-8"))
        except (OSError, ValueError):
            pass
    seen, problems = set(), []
    for p in hooklib.candidate_paths(event):
        if p in seen or not is_doc_page(p) or not os.path.isfile(p):
            continue
        seen.add(p)
        problems += lint(p, terms)
    if problems:
        print("Doc lint found issues. Fix them and save again:\n" + "\n".join(problems), file=sys.stderr)
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
