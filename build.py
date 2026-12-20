#!/usr/bin/env python3
"""Build the workshop site into _site/.   python3 build.py [--preview FILE.html]

src/        the page, its style and script, the list of versions, and which pages changed (changes.json)
assets/     one picture per version with its 128 pages (16 x 8)
redirects   the book lived at printlab.awalkaday.art until v1.0.0: each old address leads to book.awalkaday.art
--preview   also writes everything into one file, to look at without a server. Standard library only.
"""
import base64, datetime, html, json, re, shutil, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent; S = R / "src"; OUT = R / "_site"; BOOK = "https://book.awalkaday.art"
REPO = "https://github.com/awalkaday/about-awalkaday-art/releases"
versions = json.loads((S / "versions.json").read_text("utf-8")); changes = json.loads((S / "changes.json").read_text("utf-8"))
old = [l.strip() for l in (S / "old-addresses.txt").read_text("utf-8").splitlines() if l.strip()]

items = "".join(f'<li><span class="n">{x["v"]}</span><div><h3>{html.escape(x["title"])}</h3><p>{html.escape(x["text"])}</p></div>'
                f'<span class="d">{x["date"]}</span><span class="l"><a href="{REPO}/download/{x["v"]}/walking-memories-{x["v"]}.pdf" aria-label="PDF of {x["v"]}, {x["mb"]} MB">PDF, {x["mb"]} MB</a>'
                f'<a href="{REPO}/tag/{x["v"]}" aria-label="Notes of {x["v"]}">Notes</a></span></li>' for x in versions)
when = subprocess.run(["git", "log", "-1", "--format=%cs"], cwd=R, capture_output=True, text=True).stdout.strip() or str(datetime.date.today())
d = datetime.date.fromisoformat(when); updated = f"{d.day} {d:%B %Y}"          # the date of the last change, from git
story = json.loads((S / "history.json").read_text("utf-8")); count = json.loads((S / "words.json").read_text("utf-8"))
steps = "".join(f'<li><span class="d">{x["date"]}</span><h3><a href="{html.escape(x["link"])}">{html.escape(x["title"])}</a></h3><p>{html.escape(x["text"])}</p></li>' for x in story)
def month(m): return f"{datetime.date(int(m[:4]), int(m[5:]), 1):%B %Y}"
by = {m: (n, k) for m, n, k in count}; TOP = 7000
bars = "".join(f'<span class="g" style="bottom:calc(1.7rem + var(--h) * {v / TOP:.4f})">{v:,}</span>' for v in (2000, 4000, 6000))
for i in range(2017 * 12 + 10, int(count[-1][0][:4]) * 12 + int(count[-1][0][5:])):
    m = f"{i // 12}-{i % 12 + 1:02d}"; n, k = by.get(m, (0, "none"))
    year = f'<span class="y{" odd" if i // 12 % 2 else ""}">{i // 12}</span>' if i % 12 == 0 else ""
    bars += f'<span class="m w-{k}" data-t="{month(m)}: {f"{n:,} words" if n else "no copy of the page in this repository"}">{year}' + (f'<b style="height:{n / TOP * 100:.2f}%"></b>' if n else "") + "</span>"
table = "".join(f"<tr><td>{month(m)}</td><td>{n:,}</td></tr>" for m, n, k in count)
def page(images):
    data = json.dumps({"versions": versions, "changes": changes, "images": images}, ensure_ascii=False).replace("</", "<\\/")
    return (S / "index.html").read_text("utf-8").replace("{{VERSIONS}}", items).replace("{{UPDATED}}", updated).replace("{{HISTORY}}", steps).replace("{{BARS}}", bars).replace("{{TABLE}}", table).replace("{{DATA}}", data)

shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir()
for d in ("assets", "fonts"): shutil.copytree(R / d, OUT / d)
for f in ("style.css", "table.js"): shutil.copy(S / f, OUT / f)
(OUT / "index.html").write_text(page({x["v"]: f'assets/{x["v"]}.jpg' for x in versions}), "utf-8")
(OUT / ".nojekyll").touch()
STUB = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>This page moved to {t}</title>
<link rel="canonical" href="{t}"><meta http-equiv="refresh" content="0; url={t}"><meta name="viewport" content="width=device-width">
<script>location.replace("{t}" + location.search + location.hash)</script></head>
<body><p>This page of the book is now at <a href="{t}">{t}</a>.</p></body></html>
"""
for a in old:
    p = OUT / a.strip("/") / "index.html"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(STUB.format(t=f"{BOOK}{a}"), "utf-8")
(OUT / "404.html").write_text(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Page not found</title>
<meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/style.css"></head>
<body><main class="wide"><h1>Not here</h1><p class="intro">This address is not in the workshop. <a id="b" href="{BOOK}">Look for it in the book</a>, or go to <a href="/">the workshop</a>.</p></main>
<script>document.getElementById("b").href = "{BOOK}" + location.pathname</script></body></html>
""", "utf-8")
(OUT / "llms-full.txt").write_text(f"The text-only edition of Walking Memories is at {BOOK}/llms-full.txt\n", "utf-8")
print(f"_site: 1 page, {len(old)} redirects")

if "--preview" in sys.argv:
    b = lambda p: base64.b64encode(p.read_bytes()).decode()
    css = re.sub(r"url\((fonts/[^)]+)\)", lambda m: f"url(data:font/woff2;base64,{b(R / m[1])})", (S / "style.css").read_text("utf-8"))
    h = page({x["v"]: "data:image/jpeg;base64," + b(R / f'assets/{x["v"]}.jpg') for x in versions})
    h = re.sub(r'src="(assets/[^"]+\.(png|jpg))"', lambda m: f'src="data:image/{"png" if m[2] == "png" else "jpeg"};base64,{b(R / m[1])}"', h)
    h = h.replace('<link rel="icon" href="assets/favicon.ico">\n', "").replace('<link rel="stylesheet" href="style.css">', f"<style>{css}</style>")
    h = h.replace('<script src="table.js"></script>', "<script>" + (S / "table.js").read_text("utf-8") + "</script>")
    Path(sys.argv[sys.argv.index("--preview") + 1]).write_text(h, "utf-8")
