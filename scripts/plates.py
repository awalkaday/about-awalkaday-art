#!/usr/bin/env python3
"""Make the picture files that the photobook pages need, from the Arweave originals.

    python3 scripts/plates.py                # make what is missing
    python3 scripts/plates.py --check        # only report missing files and photographs shown twice

  * assets/photos/tNNNN-<name>.jpg   1600 px, for every token used in impression.md (plates and walks)
  * assets/photos/index/<token>.jpg   420 px, for all 263 (the visual index in the Postscript)

Every original is checked against the SHA-256 in _data/tokens.csv. Originals are kept in .photo-cache/originals/
(ignored by git, about 1.5 GB for all). Needs Pillow, and arweave.net for originals that are not cached.
"""
import argparse, csv, hashlib, re, sys, urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".photo-cache" / "originals"
TOKENS = {r["token_id"]: r for r in csv.DictReader((ROOT / "_data" / "tokens.csv").open(encoding="utf-8"))}


def large(t):
    return ROOT / "assets/photos" / f"t{int(t):04d}-{TOKENS[t]['name'].replace(' ', '-').replace('.', '-')}.jpg"


def small(t):
    return ROOT / "assets/photos/index" / f"{t}.jpg"


def used():
    """Tokens shown large: plates and walks in impression.md, figures in the chapters."""
    book = (ROOT / "impression.md").read_text(encoding="utf-8")
    book = re.sub(r"\{% comment %\}.*?\{% endcomment %\}", "", book, flags=re.S)
    out = re.findall(r'plate\.html token="(\d+)"', book) + re.findall(r'data-token="(\d+)"', book)
    out += [t for pair in re.findall(r'pair\.html first="(\d+)" second="(\d+)"', book) for t in pair]
    for group in re.findall(r'tokens="([\d,]+)"', book):
        out += group.split(",")
    for chapter in re.findall(r"include_relative (_chapters/[\w-]+\.md)", book):
        out += re.findall(r'data-token="(\d+)"', (ROOT / chapter).read_text(encoding="utf-8"))
    return out


def original(t):
    file = CACHE / f"{int(t):04d}.jpg"
    if not file.exists():
        req = urllib.request.Request(f"https://arweave.net/raw/{TOKENS[t]['image_txid']}", headers={"user-agent": "walking-memories"})
        CACHE.mkdir(parents=True, exist_ok=True)
        file.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    if hashlib.sha256(file.read_bytes()).hexdigest() != TOKENS[t]["image_sha256"]:
        sys.exit(f"token {t}: the file does not match its SHA-256 ({file})")
    return file


def make(t, target, px, quality):
    from PIL import Image
    with Image.open(original(t)) as im:
        im.draft("RGB", (px * 2, px * 2))
        im = im.convert("RGB")
        im.thumbnail((px, px), Image.LANCZOS)
        target.parent.mkdir(parents=True, exist_ok=True)
        im.save(target, "JPEG", quality=quality, optimize=True, progressive=True)


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--check", action="store_true")
check = ap.parse_args().check
shown = used()
twice = [t for t, n in Counter(shown).items() if n > 1 and t not in ("250", "211")]     # cover and back cover come back on purpose
jobs = [(t, large(t), 1600, 85) for t in dict.fromkeys(shown)] + [(t, small(t), 420, 82) for t in TOKENS]
missing = [j for j in jobs if not j[1].exists()]
print(f"{len(set(shown))} of {len(TOKENS)} photographs shown large, all {len(TOKENS)} in the index; {len(missing)} files missing")
if twice:
    print("shown large more than once: tokens " + ", ".join(sorted(twice, key=int)))
if not check:
    for job in missing:
        make(*job)
    print(f"made {len(missing)} files")
sys.exit(bool(twice or (check and missing)))
