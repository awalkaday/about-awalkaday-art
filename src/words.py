#!/usr/bin/env python3
"""Count the words of the book at the end of each month, from the git history.   python3 src/words.py > src/words.json

Run it in a full clone of awalkaday/about-awalkaday-art. Until July 2024 the text is the page index.html of the branch `about`
(April 2022: the first copy, on `main`); then the Markdown files of the branch `book`. Left out: code, addresses, the list of photographs."""
import datetime, html, json, re, subprocess
def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True, errors="replace").stdout
def words(t):
    t = re.sub(r"(?s)<!--.*?-->|<(script|style|head)\b.*?</\1>", "", t)
    return len(re.findall(r"[^\W_][\w'’-]*", html.unescape(re.sub(r"<[^>]+>", " ", t))))
def markdown(t):
    t = re.sub(r"(?s)^---\n.*?\n---\n|```.*?```", "", t); t = re.sub(r"\{%.*?%\}|https?://\S+", "", t)
    return words(re.sub(r"\]\([^)]*\)", "]", t))
def book(c):
    fs = [f for f in git("ls-tree", "-r", "--name-only", c).split("\n") if f.endswith(".md") and not re.search(r"SUMMARY|postscript|license", f, re.I)]
    return sum(markdown(git("show", f"{c}:{f}")) for f in fs)
out = [["2017-11", 312, "page"]]                       # the page printed in the Artist Statement
today = datetime.date.today()
for m in range(2022 * 12 + 3, today.year * 12 + today.month):
    y, k = divmod(m, 12); name = f"{y}-{k + 1:02d}"; isbook = name >= "2024-07"
    end = datetime.date(y + (k == 11), (k + 1) % 12 + 1, 1)
    c = git("log", "-1", f"--until={end}T00:00:00", "--first-parent", "--format=%h", "origin/book" if isbook else "origin/about").strip()
    if name < "2023-03": c = "7660a21"
    out.append([name, book(c) if isbook else words(git("show", f"{c}:index.html")), "book" if isbook else "page"])
print(json.dumps(out))
