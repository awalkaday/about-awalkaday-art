#!/usr/bin/env python3
"""
Black-and-white copies of the pictures that are not part of the 263 photographs: badges, logos, screenshots, snapshots,
and the six Instagram posts outside the minted series (captured from instagram.com/walk.day on 24 December 2026).

    python3 scripts/mono.py                 write assets/mono/ from the colour originals, which are never changed
    python3 scripts/mono.py --pdf out.pdf   list the pages of a PDF that still show colour [--summary summary.md]

The print chapters and the web pages use the copies. The photographs of the series are never converted: they are shown as they were minted.
assets/mono/bruzz-newspaper.png was cut out by hand from fn-e1zgwaaqhvna-b340bb54.jpg and is not rebuilt here
(bruzz-newspaper-web.jpg is the same on black, lighter to load).
Needs pillow; --pdf also needs poppler (pdftoppm).
"""
import argparse, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "mono"
EXT, BOOK = ROOT / "assets" / "external", ROOT / ".gitbook" / "assets"
SOURCES = {
    "freecodecamp-certificate-2021.png": EXT / "freecodecamp-responsivewebdesign-dafe237a.png",
    "kzg-ceremony-2023.png": EXT / "kzg-ceremony-contributor-2023-logo-16976-6133b67a.png",
    "ethglobal-brussels-2024.png": EXT / "ba72648e-b534-4630-80bf-caf648ee9ba9-c5a8e30d.png",
    "superhack-2024.png": EXT / "a1aed95e-3455-435f-8e8e-a13c1c4e7d29-6b754f99.png",
    "x-profile-2025.png": BOOK / "twitter-profile-summer2025.PNG",
    "web-gallery.png": BOOK / "web-gallery-overview.PNG",
    "github-activity-2011.png": BOOK / "Screenshot-daqhris-GitContributions-Activity-2011.png",
    "sculpture-1.jpg": BOOK / "IMG_20240508_162733_3-01.jpeg",
    "sculpture-2.jpg": BOOK / "IMG_20240508_162755_1-01.jpeg",
    "sculpture-3.jpg": BOOK / "IMG_20240508_162716_4.jpg",
    "logo-ethereum.png": EXT / "eth-logo-landscape-purple.png",
    "logo-cgra.png": EXT / "logo-cgvs-cgra-f2c3827d.png",
    "logo-cce.png": EXT / "wlogo-fr-3c1607fa.png",
    "logo-art.svg": EXT / "Dot_Art_logo.svg",
    "logo-freecodecamp.png": BOOK / "freecodecamp_alternative_logo.png",
    "instagram-BWvILEmAPcy.jpg": EXT / "instagram-BWvILEmAPcy.jpg",
    "instagram-BXlkT6igTqq.jpg": EXT / "instagram-BXlkT6igTqq.jpg",
    "instagram-CkWOfX2DCPU.jpg": EXT / "instagram-CkWOfX2DCPU.jpg",
    "instagram-C4lci5_r0a8.jpg": EXT / "instagram-C4lci5_r0a8.jpg",
    "instagram-C8casQwtnMP.jpg": EXT / "instagram-C8casQwtnMP.jpg",
    "instagram-C9sw6ZeNs7x.jpg": EXT / "instagram-C9sw6ZeNs7x.jpg",
    "gitbook-book-awalkaday-art.jpg": EXT / "gitbook-book-awalkaday-art.jpg",
    "royal-arms.svg": EXT / "coat-of-arms-of-the-king-of-the-belgians-ffa89a5b.svg",
}


def grey(match):
    h = match[1]
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#" + f"{round(.299 * r + .587 * g + .114 * b):02x}" * 3


def build():
    OUT.mkdir(exist_ok=True)
    for name, source in SOURCES.items():
        target = OUT / name
        if source.suffix == ".svg":
            svg = source.read_text(encoding="utf-8")
            target.write_text(re.sub(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b(?=[\"';\s])", grey, svg), encoding="utf-8")
            continue
        from PIL import ImageOps
        picture = ImageOps.exif_transpose(Image.open(source))
        has_alpha = picture.mode in ("RGBA", "LA", "P")
        picture = picture.convert("RGBA").convert("LA") if has_alpha else picture.convert("L")
        picture.thumbnail((1600, 1600), Image.LANCZOS)
        picture.save(target, **({"quality": 90} if target.suffix == ".jpg" else {"optimize": True}))
    print(f"{len(SOURCES)} pictures in {OUT.relative_to(ROOT)}")


def coloured_pages(pdf):
    found = []
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "40", "-png", pdf, f"{tmp}/p"], check=True)
        for file in sorted(Path(tmp).glob("p-*.png")):
            r, g, b = Image.open(file).convert("RGB").split()
            spread = ImageChops.subtract(ImageChops.lighter(ImageChops.lighter(r, g), b), ImageChops.darker(ImageChops.darker(r, g), b))
            if sum(spread.histogram()[25:]) > 8:         # the faint natural tint of two photographs stays below
                found.append(int(file.stem.split("-")[-1]))
    return found


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf")
    ap.add_argument("--summary")
    a = ap.parse_args()
    if not a.pdf:
        sys.exit(build())
    pages = coloured_pages(a.pdf)
    line = "- pages showing colour: " + (", ".join(map(str, pages)) if pages else "none")
    print(line)
    if a.summary:
        with open(a.summary, "a", encoding="utf-8") as f:
            f.write("\n" + line + "\n")
