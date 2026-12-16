#!/usr/bin/env python3
"""TEST: every Gate Zero page ends with the footer, and the footer links to Contact (/contact/).

TEST. Written by Training Warden, 2026-12-16, gate order GZ-2026-12-16-0017.
Will, 2026-12-16: "Site bottom is empty". The gate-zero pages had no footer at all.

Also checks that the "What does it cost?" FAQ answer and its structured data twin point to the
pricing section and do not say the cost "gets set in a talk, not printed here".

Run from the repo root: python3 gate-zero/tests/test_footer.py
Standard library only. Reads files; changes nothing.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GZ = os.path.dirname(HERE)
PAGES = ["index.html", os.path.join("mission", "index.html"), os.path.join("roster", "index.html")]
LINKS = ["/gate-zero/", "/gate-zero/mission/", "/gate-zero/roster/", "/contact/"]

fails = 0


def report(ok, name, detail=""):
    global fails
    if not ok:
        fails += 1
    print(("PASS: " if ok else "FAIL: ") + "TEST " + name + ("" if ok else " -- " + str(detail)[:400]))


def main():
    for rel in PAGES:
        t = open(os.path.join(GZ, rel), encoding="utf-8").read()
        m = re.search(r"<footer\b[^>]*>(.*?)</footer>", t, re.S)
        report(bool(m), "%s has a footer" % rel)
        if not m:
            continue
        foot = m.group(1)
        missing = [h for h in LINKS if 'href="%s"' % h not in foot]
        report(not missing, "%s footer has Home, Mission, Roster and Contact links" % rel, missing)
        report("Gate Zero" in foot and "Follow Your Will" in foot, "%s footer names Gate Zero and Follow Your Will" % rel)
        report("2026" in foot, "%s footer has the 2026 copyright line" % rel)
        after = t[m.end():]
        after = re.sub(r"<script\b.*?</script>", "", after, flags=re.S)
        after = re.sub(r"</?(body|html)>", "", after).strip()
        report(not after, "%s nothing follows the footer except scripts" % rel, after[:200])
        report(".gz-footer" in t, "%s styles the footer" % rel)

    home = open(os.path.join(GZ, "index.html"), encoding="utf-8").read()
    bad = "not printed here"
    report(bad not in home, "home FAQ cost answer no longer says the cost is not printed")
    faq = re.search(r"<h3>What does it cost\?</h3>\s*<p>(.*?)</p>", home, re.S)
    need = ["pricing section", "$250", "$2,500", "$500", "by quote"]
    report(bool(faq) and all(n in faq.group(1) for n in need), "home FAQ cost answer points to the pricing and names each price",
           faq.group(1) if faq else None)
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', home, re.S)
    ans = None
    if ld:
        for q in json.loads(ld.group(1)).get("mainEntity", []):
            if q.get("name") == "What does it cost?":
                ans = q["acceptedAnswer"]["text"]
    report(bool(faq) and ans is not None and ans.strip() == re.sub(r"<[^>]+>", "", faq.group(1)).strip(),
           "home FAQ cost structured data matches the visible answer", ans)

    print("RESULT: %s" % ("FAILED" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
