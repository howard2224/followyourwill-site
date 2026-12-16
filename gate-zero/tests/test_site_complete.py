#!/usr/bin/env python3
"""TEST: Gate Zero website completion checks (gate-zero/ pages only).

TEST. Written by Training Warden, 2026-12-16, gate order GZ-2026-12-16-0012.
Checks the machine-checkable acceptance items in gate-zero/SITE-COMPLETE-SPEC.md (A1 to A12).
Baseline expectation: many FAIL, because the site is not finished yet.
A lesson passes only when its own checks pass and no check that passed before now fails.

Run from the repo root: python3 gate-zero/tests/test_site_complete.py
Standard library only. Reads files; changes nothing.
"""
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
GZ = os.path.dirname(HERE)            # gate-zero/
ROOT = os.path.dirname(GZ)           # repo root
BASE = "https://followyourwill.com"
PAGES = {
    "home": ("index.html", BASE + "/gate-zero/"),
    "mission": (os.path.join("mission", "index.html"), BASE + "/gate-zero/mission/"),
    "roster": (os.path.join("roster", "index.html"), BASE + "/gate-zero/roster/"),
}
MAX_IMAGE_BYTES = 500_000

RESULTS = []


def check(item, name, ok, detail=""):
    RESULTS.append((item, name, bool(ok), detail))
    print(("PASS: " if ok else "FAIL: ") + "TEST %s %s" % (item, name) + ("" if ok else " -- " + str(detail)[:600]))


class Doc(HTMLParser):
    """Collects tags with attributes, the tab-bar links, and visible text."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []          # (tag, dict(attrs), in_nav)
        self.text = []
        self.nav_depth = 0
        self.skip = 0
        self.ids_order = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "nav":
            self.nav_depth += 1
        if tag in ("style", "script"):
            self.skip += 1
        self.tags.append((tag, a, self.nav_depth > 0))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in ("style", "script"):
            self.skip -= 1

    def handle_endtag(self, tag):
        if tag == "nav" and self.nav_depth:
            self.nav_depth -= 1
        if tag in ("style", "script") and self.skip:
            self.skip -= 1

    def handle_data(self, d):
        if not self.skip:
            self.text.append(d)


def load(key):
    rel, url = PAGES[key]
    path = os.path.join(GZ, rel)
    raw = open(path, encoding="utf-8").read()
    d = Doc()
    d.feed(raw)
    d.raw = raw
    d.rel = "gate-zero/" + rel.replace(os.sep, "/")
    d.url = url
    d.visible = re.sub(r"\s+", " ", " ".join(d.text))
    return d


def meta(d, key):
    for tag, a, _ in d.tags:
        if tag == "meta" and (a.get("property") == key or a.get("name") == key):
            return a.get("content", "")
    return None


def canonical(d):
    for tag, a, _ in d.tags:
        if tag == "link" and "canonical" in a.get("rel", "").split():
            return a.get("href", "")
    return None


def title(d):
    m = re.search(r"<title>(.*?)</title>", d.raw, re.S | re.I)
    return m.group(1).strip() if m else ""


def fonts(d):
    out = []
    for tag, a, _ in d.tags:
        if tag == "link" and "fonts.googleapis.com/css" in a.get("href", ""):
            out += re.findall(r"family=([^:&]+)", a["href"])
    return sorted(f.replace("+", " ") for f in out)


def local_path(href):
    """Map a site URL to a file in the repo, or None if external."""
    if href.startswith(BASE):
        href = href[len(BASE):] or "/"
    if not href.startswith("/"):
        return None
    p = href.split("#")[0].split("?")[0]
    fp = os.path.join(ROOT, p.lstrip("/"))
    if p.endswith("/"):
        fp = os.path.join(fp, "index.html")
    return fp


def main():
    docs = {k: load(k) for k in PAGES}

    # A1: each page names itself in canonical and share tags
    for k, d in docs.items():
        c, ou, ot, tt = canonical(d), meta(d, "og:url"), meta(d, "og:title"), meta(d, "twitter:title")
        t = title(d)
        ok = c == d.url and ou == d.url and ot == t and tt == t
        check("A1", "%s canonical and share tags name this page" % k, ok,
              "canonical=%s og:url=%s og:title=%r twitter:title=%r title=%r expected url %s" % (c, ou, ot, tt, t, d.url))

    # A2: no dead references on Home
    h = docs["home"]
    hits = [s for s in ("foot of this page",) if s in h.raw]
    hits += re.findall(r"as section \d+ describes", h.raw)
    check("A2", "home has no 'foot of this page' or 'as section N describes'", not hits, hits)

    # A3: one clear CTA per page to /contact/, outside the tab bar, with the credited line
    for k, d in docs.items():
        ctas = [a.get("href") for tag, a, in_nav in d.tags
                if tag == "a" and a.get("href", "").rstrip("/") in ("/contact", BASE + "/contact") and not in_nav]
        credited = "$250, credited in full toward any build" in d.visible
        check("A3", "%s has a contact call to action outside the tab bar, with the $250 credited line" % k,
              len(ctas) >= 1 and credited, "contact links outside nav=%d credited line=%s" % (len(ctas), credited))
    for k, d in docs.items():
        bad = [a.get("href") for tag, a, _ in d.tags
               if tag == "a" and re.search(r"/checkout|stripe\.com|buy\.|paypal", a.get("href", ""), re.I)]
        check("A3b", "%s has no checkout or payment link" % k, not bad, bad)

    # A4: hero framed as an agent skills harness
    h1s = [1 for tag, a, _ in h.tags if tag == "h1"]
    check("A4", "home has one h1 and says 'agent skills harness'",
          len(h1s) == 1 and "agent skills harness" in h.visible.lower(),
          "h1 count=%d harness mention=%s" % (len(h1s), "agent skills harness" in h.visible.lower()))

    # A5: how the harness works section, five steps in order
    m = re.search(r"<h2[^>]*>\s*How the harness works\s*</h2>(.*?)(?=<h2|\Z)", h.raw, re.S | re.I)
    if not m:
        check("A5", "home has a 'How the harness works' section with the five steps in order", False, "no such h2")
    else:
        seg = re.sub(r"<[^>]+>", " ", m.group(1)).lower()
        pos, ok = -1, True
        for w in ("order", "gate", "required skills", "program", "check"):
            i = seg.find(w, pos + 1)
            if i < 0:
                ok = False
                break
            pos = i
        check("A5", "home has a 'How the harness works' section with the five steps in order",
              ok and "will" in seg, "steps in order=%s mentions Will=%s" % (ok, "will" in seg))

    # A6: skills/programs section linked to the roster, no desk that the roster lacks
    roster_links = [a.get("href") for tag, a, in_nav in docs["home"].tags
                    if tag == "a" and a.get("href", "").rstrip("/").endswith("/gate-zero/roster") and not in_nav]
    check("A6", "home links to the Roster page outside the tab bar", bool(roster_links), "none")
    rtext = docs["roster"].visible.lower()
    roster_desks = set(x.strip().lower() for x in re.findall(r"([A-Z][A-Za-z\-]*(?: [A-Z][A-Za-z\-]*)*) desk\b", docs["roster"].visible))
    # a desk mention on Home is "<Name> desk" where Name is capitalized; ordinary phrases ("every desk") are not desks
    named = set(x.strip().lower() for x in re.findall(r"\b([A-Z][A-Za-z\-]*(?: [A-Z][A-Za-z\-]*)*) desk\b", h.visible))
    missing = sorted(n for n in named if n not in roster_desks)
    check("A6", "every desk named on home is on the Roster page", not missing, missing)

    # A7: proof without invented proof
    low = h.visible.lower()
    invented = [w for w in ("testimonial", "customers say", "what our customers") if w in low]
    pct = re.findall(r"\d+\s?%", h.visible)
    check("A7", "home shows proof and no testimonial or percentage claims",
          "proof" in low and not invented and not pct, "invented=%s percentages=%s" % (invented, pct))

    # A8: pricing section, PROPOSED labels
    pm = re.search(r"<h2[^>]*>[^<]*(pric|plans)[^<]*</h2>(.*?)(?=<h2|\Z)", h.raw, re.S | re.I)
    if not pm:
        check("A8", "home has a pricing section with the $250 Workflow Map and PROPOSED on every other price",
              False, "no pricing heading")
    else:
        seg_html = pm.group(0)  # heading counts: "Pricing (PROPOSED)"
        seg = re.sub(r"<[^>]+>", " ", seg_html)
        amounts = re.findall(r"\$\s?\d[\d,]*", seg)
        others = [a for a in amounts if a.replace(" ", "") != "$250"]
        ok = "$250" in seg and "credited in full toward any build" in seg and (not others or "PROPOSED" in seg)
        check("A8", "home has a pricing section with the $250 Workflow Map and PROPOSED on every other price",
              ok, "amounts=%s PROPOSED=%s" % (amounts, "PROPOSED" in seg))

    # A9: same fonts on all three pages, no dead fyw-tabs block
    fl = {k: fonts(d) for k, d in docs.items()}
    check("A9", "all three pages load the same fonts", len(set(tuple(v) for v in fl.values())) == 1, fl)
    for k, d in docs.items():
        check("A9", "%s has no unused fyw-tabs style block" % k, "fyw-tabs" not in d.raw, "fyw-tabs present")

    # A10: image weight and lazy room art
    for k, d in docs.items():
        heavy = []
        for tag, a, _ in d.tags:
            srcs = []
            if tag in ("img",) and a.get("src"):
                srcs.append(a["src"])
            if tag == "source" and a.get("srcset"):
                srcs += [s.strip().split(" ")[0] for s in a["srcset"].split(",")]
            for s in srcs:
                fp = local_path(s)
                if fp and os.path.isfile(fp) and os.path.getsize(fp) > MAX_IMAGE_BYTES:
                    heavy.append("%s (%d bytes)" % (s, os.path.getsize(fp)))
        check("A10", "%s loads no image over %d bytes" % (k, MAX_IMAGE_BYTES), not heavy, heavy)
    room = [a for tag, a, _ in h.tags if tag == "img" and "room-art" in a.get("src", "")]
    check("A10", "home room art loads lazily", bool(room) and all(a.get("loading") == "lazy" for a in room),
          "room art imgs=%s" % [(a.get("src"), a.get("loading")) for a in room])

    # A11: focus ring not gold on sky
    for k, d in docs.items():
        rules = re.findall(r"\.gz-tabs a:focus-visible\s*{([^}]*)}", d.raw)
        gold = [r for r in rules if "var(--gold)" in r or "#c6a15b" in r.lower()]
        check("A11", "%s tab focus ring is not gold on sky" % k, bool(rules) and not gold,
              "focus rules=%s" % [r.strip() for r in rules])

    # A12: final pass basics
    for k, d in docs.items():
        vp = meta(d, "viewport") or ""
        check("A12", "%s has viewport meta and a width breakpoint" % k,
              "width=device-width" in vp and re.search(r"@media[^{]*max-width", d.raw) is not None, vp)
        lang = re.search(r"<html[^>]*\blang=\"([^\"]+)\"", d.raw)
        h1n = sum(1 for tag, a, _ in d.tags if tag == "h1")
        check("A12", "%s has lang and one h1" % k, bool(lang) and h1n == 1, "h1=%d" % h1n)
        broken = []
        for tag, a, _ in d.tags:
            refs = []
            if tag == "a" and a.get("href"):
                refs.append(a["href"])
            if tag in ("img", "script") and a.get("src"):
                refs.append(a["src"])
            if tag in ("link",) and a.get("href") and "stylesheet" in a.get("rel", "") or (tag == "link" and "icon" in a.get("rel", "")):
                refs.append(a.get("href", ""))
            if tag == "source" and a.get("srcset"):
                refs += [s.strip().split(" ")[0] for s in a["srcset"].split(",")]
            for r in refs:
                if r.startswith("#") or r.startswith("mailto:") or r.startswith("http") and not r.startswith(BASE):
                    continue
                fp = local_path(r)
                if fp and not os.path.exists(fp):
                    broken.append(r)
        noalt = [a.get("src") for tag, a, _ in d.tags if tag == "img" and not a.get("alt", "").strip()]
        check("A12", "%s internal links and assets resolve, every img has alt" % k, not broken and not noalt,
              "broken=%s no alt=%s" % (broken, noalt))

    fails = [(i, n) for i, n, ok, _ in RESULTS if not ok]
    print("SUMMARY: %d checks, %d PASS, %d FAIL" % (len(RESULTS), len(RESULTS) - len(fails), len(fails)))
    by = {}
    for i, n in fails:
        by.setdefault(i, 0)
        by[i] += 1
    print("FAILS BY ITEM: " + ", ".join("%s=%d" % kv for kv in sorted(by.items())))
    print("RESULT: %s" % ("FAILED" if fails else "OK"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
