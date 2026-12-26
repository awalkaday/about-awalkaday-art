"""A photograph written in characters (A5, v0.8.4).

Reads one of the 263 (never changing it) and writes it as monospace characters, darkest = densest,
so the picture can be set as text: a book "sans papier". The whole square is used, white margin included.
    python3 scripts/as-text.py 247 120 > _includes/as-text-247.txt
"""
import sys, glob
from PIL import Image
token, cols = sys.argv[1], int(sys.argv[2])
f = glob.glob(f"assets/photos/t{int(token):04d}-*.jpg")[0]
im = Image.open(f).convert("L")
rows = int(cols * im.height / im.width * 0.5)      # a mono cell is about twice as tall as wide
im = im.resize((cols, rows), Image.LANCZOS)
ramp = " .'`^,:;-~=+*cozXO#%@"[::-1][::-1]          # light to dark
ramp = " .,:;-~=+*xzoO#%@"
out = []
for y in range(rows):
    line = "".join(ramp[(255 - im.getpixel((x, y))) * (len(ramp) - 1) // 255] for x in range(cols))
    out.append(line.rstrip())
print("\n".join(out))
