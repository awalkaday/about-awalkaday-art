#!/usr/bin/env python3
"""python3 compare.py old.pdf new.pdf v1.0.0   Write assets/v1.0.0.jpg and add the version to src/changes.json.

0 = the page is the same, -1 = changed, n = it was page n. A page is the same when its picture and its letters are."""
import json, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parent; N = 124

def read(pdf):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "50", "-png", pdf, d + "/p"], check=True)
        ims = [Image.open(f).convert("RGB").copy() for f in sorted(Path(d).glob("*.png"))]
    letters = []
    for i, p in enumerate(subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout.split("\f")[:len(ims)]):
        w = re.sub(r"v\d+\.\d+\.\d+", "", p).split()
        if str(i + 1) in w: w.reverse(); w.remove(str(i + 1))          # the page's own number
        letters.append(re.sub(r"\W", "", "".join(sorted("".join(w)))))
    # the last line of the picture holds the page number: leave it out
    return ims, np.stack([np.asarray(i.resize((146, 146), Image.BOX), dtype=np.float32)[:134] for i in ims]), letters

old, new, v = sys.argv[1:4]
_, pa, pt = read(old); ims, a, t = read(new)
assert len(ims) == len(pt) == 128, "the book has 128 pages"
out = []
for i in range(128):
    d = np.abs(pa - a[i]).mean(axis=(1, 2, 3)); same = lambda j: d[j] < 0.55 and pt[j] == t[i]
    out.append(0 if same(i) else next((int(j) + 1 for j in d.argsort()[:3] if same(j)), -1))
sheet = Image.new("RGB", (16 * N, 8 * N), "white")
for i, im in enumerate(ims): sheet.paste(im.resize((N, N), Image.LANCZOS), ((i % 16) * N, (i // 16) * N))
sheet.save(R / f"assets/{v}.jpg", quality=72, optimize=True, progressive=True)
f = R / "src/changes.json"; c = json.loads(f.read_text()); c[v] = out; f.write_text(json.dumps(c))
print(v, "changed", [i + 1 for i, x in enumerate(out) if x == -1], "moved", sum(x > 0 for x in out), "same", out.count(0))
