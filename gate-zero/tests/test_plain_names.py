#!/usr/bin/env python3
"""TEST: no old program name under the Gate Zero pages (gate-zero/), comments included.

Will, 2026-12-15/16: "All the programs must be dehumanized." "His program he runs is unhidden news."
"I don't want old members conflicting with new ones. Especially in a file name and code level."
Written by Training Warden (gate order GZ-2026-12-16-0011).

Fails when any file or folder under gate-zero/ (this tests/ folder excepted) carries, in its path or its
text (HTML comments and CSS comments included):
  - an old name from name_aliases.json (skill ids and program labels), or
  - a banned personal or mythic name from banned_names.json.
Both lists are copies of howard2224/gate-zero gatezero/*.json at abdfbca (PR 248), kept beside this TEST.

Matching, so ordinary page code is not flagged:
  - Names match as whole words, any case. A hyphen or underscore joins a word, so the CSS "max-width"
    is not the banned name "max".
  - "max" is not flagged when it is the CSS function max(...) or part of max-width; as a bare word it is.
  - An old skill id also matches with its underscores written as spaces or hyphens.
  - Agent names in the allow list (Devi, Kali, Karma, Claude) are agents, not programs, and are not
    flagged. Bolt is allowed only as a persona, never on these program pages, so Bolt is flagged.

Run: python3 gate-zero/tests/test_plain_names.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)  # gate-zero/
TEXT_EXT = {".html", ".htm", ".css", ".js", ".json", ".txt", ".xml", ".md", ".svg"}
AGENT_NAMES = {"devi", "kali", "karma", "claude"}

FAILS = []


def check(name, cond, detail=""):
    print(("PASS: " if cond else "FAIL: ") + "TEST " + name + ("" if cond else " -- " + str(detail)[-1500:]))
    if not cond:
        FAILS.append(name)


def word_re(name):
    parts = [re.escape(p) for p in re.split(r"[_\s-]+", name.lower()) if p]
    body = r"[_\s-]+".join(parts)
    tail = r"(?![a-z0-9_(-])" if name.lower() == "max" else r"(?![a-z0-9_-])"
    return re.compile(r"(?<![a-z0-9_-])" + body + tail, re.I)


def main():
    aliases = json.load(open(os.path.join(HERE, "name_aliases.json"), encoding="utf-8"))
    banned = json.load(open(os.path.join(HERE, "banned_names.json"), encoding="utf-8"))
    olds = sorted(set(aliases.get("skills", {})) | set(aliases.get("labels", {})) | set(aliases.get("desks", {}) or {}))
    bans = sorted(b for b in banned["banned"] if b.lower() not in AGENT_NAMES)
    check("the old-name list and the banned list loaded", len(olds) > 400 and len(bans) > 50, (len(olds), len(bans)))
    pats = [("old name", n, word_re(n)) for n in olds] + [("banned name", n, word_re(n)) for n in bans]

    hits = []
    scanned = 0
    for root, dirs, files in os.walk(SITE):
        if os.path.abspath(root) == HERE or os.path.abspath(root).startswith(HERE + os.sep):
            dirs[:] = []
            continue
        for name in list(dirs) + files:
            rel = os.path.relpath(os.path.join(root, name), SITE)
            for kind, n, rx in pats:
                if rx.search(name):
                    hits.append("path %s: %s '%s'" % (rel, kind, n))
        for f in files:
            if os.path.splitext(f)[1].lower() not in TEXT_EXT:
                continue
            p = os.path.join(root, f)
            rel = os.path.relpath(p, SITE)
            scanned += 1
            with open(p, encoding="utf-8", errors="replace") as fh:
                for i, line in enumerate(fh, 1):
                    for kind, n, rx in pats:
                        if rx.search(line):
                            hits.append("%s:%d: %s '%s' | %s" % (rel, i, kind, n, line.strip()[:120]))
    check("at least one Gate Zero page was scanned", scanned >= 3, scanned)
    check("no old or banned program name under gate-zero/, comments included", not hits, "\n" + "\n".join(hits))

    # the TEST itself catches a planted old name, in a comment too
    probe = "<!-- credit (Vulcan, 2026-12-03) --> <p>thoth_humanizer</p>"
    check("a planted banned name in a comment is caught", any(rx.search(probe) for k, n, rx in pats if n == "vulcan"))
    check("a planted old skill id is caught", any(rx.search(probe) for k, n, rx in pats if n == "thoth_humanizer"))
    check("CSS max-width is not read as the banned name max",
          not any(rx.search("max-width: 100%; height: max(1px, 2px)") for k, n, rx in pats if n == "max"))

    print("RESULT: %s" % ("FAILED " + ", ".join(FAILS) if FAILS else "OK"))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
