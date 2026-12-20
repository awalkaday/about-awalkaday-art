#!/usr/bin/env python3
"""
Spoken descriptions of the photographs, for people who do not see them.

    python3 scripts/photo-alt.py            write them into the chapters, in print and on the web
    python3 scripts/photo-alt.py --check    only say what is missing or out of date

The texts live in one place, _data/photo_alt.yml, by token ID. Full pages, walks and both indexes read that file when the
site is built; photographs inside a chapter carry the text in their own line, which this script keeps up to date.
A photograph without a description keeps its name.
"""
import argparse, csv, html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = {r["token_id"]: r["name"] for r in csv.DictReader((ROOT / "_data" / "tokens.csv").open(encoding="utf-8"))}
TEXTS = dict(re.findall(r'(?m)^"(\d+)": "(.*)"$', (ROOT / "_data" / "photo_alt.yml").read_text(encoding="utf-8")))

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--check", action="store_true")
a = ap.parse_args()

unknown = sorted(set(TEXTS) - set(TOKENS))
if unknown:
    sys.exit(f"no such token: {', '.join(unknown)}")
stale = 0
for file in sorted([*ROOT.glob("*.md"), *ROOT.glob("*-*/*.md"), *ROOT.glob("_chapters/*.md")]):
    if file.name in ("README.md", "SUMMARY.md") and file.parent == ROOT:
        continue
    with file.open(encoding="utf-8", newline="") as f:
        old = f.read()

    def describe(tag):
        token = re.search(r'data-token="(\d+)"', tag[0])
        if not token or token[1] not in TOKENS:
            return tag[0]
        text = html.escape(TEXTS.get(token[1], TOKENS[token[1]]))
        return re.sub(r'alt="[^"]*"', lambda _: f'alt="{text}"', tag[0])

    new = re.sub(r"<img[^>]*>", describe, old)
    if new != old:
        stale += 1
        print(("out of date: " if a.check else "written: ") + str(file.relative_to(ROOT)))
        if not a.check:
            with file.open("w", encoding="utf-8", newline="") as f:
                f.write(new)
print(f"{len(TEXTS)} of {len(TOKENS)} photographs described")
sys.exit(1 if a.check and stale else 0)
