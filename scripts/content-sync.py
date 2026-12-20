#!/usr/bin/env python3
"""
Keep the three copies of the text honest:  GitBook (branch `book`)  ->  web pages  ->  print chapters.

    python3 scripts/content-sync.py incoming [--ref origin/book] [--patch]
        What GitBook changed since the last time `book` was merged into this branch, which web
        page and print chapter each change belongs to, and whether we also edited that page
        here (= a merge conflict is likely).  --patch prints the GitBook-side diffs.

    python3 scripts/content-sync.py drift [--diff CHAPTER]
        Wording differences between each print chapter (_chapters/*.md) and its web page.
        Only the words a reader sees are compared: markup, links, photos, page labels
        (FRONT-1, 12 ...), photo names and where the title is stored do not count. The Postscript
        is skipped: in print it is the visual index, made from _data/tokens.csv.  --diff shows the words.

    python3 scripts/content-sync.py toc
        Cross-checks SUMMARY.md (GitBook's table of contents), _data/toc.yml (the web menu),
        data/chapters-map.csv and impression.md (what the PDF includes).

The page <-> chapter map lives in data/chapters-map.csv. Standard library only.
"""
import argparse, csv, difflib, html, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout


def chapter_map():
    with (ROOT / "data" / "chapters-map.csv").open(newline="", encoding="utf-8") as f:
        return [(r["chapter"], r["web_page"]) for r in csv.DictReader(f)]


LABEL = re.compile(r"(COVER|OUTLINE|(FRONT|ANNEX|BACK)-\d+|\d{1,2})$")


def words(text):
    """The words a reader sees, without markup. Title and description may sit in the front matter."""
    text = text.lstrip("\ufeff").replace("\r\n", "\n")
    head, m = "", re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m:
        text = text[m.end():]
        found = {k: v.strip().strip('"') for k, v in re.findall(r"(?m)^(title|description):\s*(.*)$", m[1])}
        head = f"{found.get('title', '')} {found.get('description', '')} "
    text = re.sub(r"\{%.*?%\}", "", text)
    text = re.sub(r"(?s)<table[^>]*data-view=\"cards\".*?</table>", "", text)                 # GitBook link cards: menus, not text
    text = re.sub(r"<figcaption>\s*awalkaday [\d.]+-\d+\s*</figcaption>", "", text)      # print places photographs differently
    text = re.sub(r"(?m)^\[[\w-]+\.md\]\([^)]*\)$", "", text)                       # web navigation stubs
    text = re.sub(r"(?m)^(<p[^>]*>)?(<strong>)?<code>[\w-]+</code>(</strong>)?(</p>)?$",
                  lambda m: "" if LABEL.search(re.sub("<[^>]+>", "", m[0])) else m[0], text)   # page label at the foot
    text = re.sub(r"→ (\[`[^`]*`\]\([^)]*\)|<a class=\"toc-page\".*?</a>)", "→ ", text)        # Reading Guide numbers
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", text)))
    text = re.sub(r"[*_`~#\\>|]", " ", head + text)
    return re.sub(r"\s+([,.;:!?])", r"\1", text).split()


def cmd_incoming(a):
    base = git("merge-base", "HEAD", a.ref).strip()
    if not base:
        sys.exit(f"no common history with {a.ref} (shallow clone? run: git fetch --unshallow)")
    n = git("rev-list", "--count", f"{base}..{a.ref}").strip()
    last = git("log", "-1", "--format=%h %ad %s", "--date=short", base).strip()
    print(f"last import point : {last}\nnew on {a.ref}: {n} commit(s)")
    theirs = {l for l in git("diff", "--name-only", base, a.ref).split("\n") if l}
    ours = {l for l in git("diff", "--name-only", base, "HEAD").split("\n") if l}
    by_page = {w: c for c, w in chapter_map()}
    if not theirs:
        print("nothing to import."); return
    print(f"\n{'GitBook changed':45} {'print chapter':28} here too?")
    for f in sorted(theirs):
        stat = git("diff", "--numstat", base, a.ref, "--", f).split()
        chap = by_page.get(f, "-" if f.endswith(".md") else "(asset)")
        flag = "CONFLICT LIKELY" if f in ours else ""
        print(f"{f:45} {chap:28} +{stat[0]}/-{stat[1]} {flag}")
        if a.patch:
            print(git("diff", base, a.ref, "--", f))
    print("\nHow to import: git merge", a.ref, "-> for each conflicted page keep OUR version and port the\n"
          "wording changes by hand (GitBook syntax differs), then repeat in _chapters/<chapter>.md if it applies.")


def cmd_drift(a):
    differ, found = 0, set()
    book = (ROOT / "impression.md").read_text(encoding="utf-8")
    notes = [words(text) for token, text in re.findall(r'(?m)^"(\d+)": "(.*)"$', (ROOT / "_data" / "photo_notes.yml").read_text(encoding="utf-8"))
             if re.search(rf'(plate\.html token|pair\.html first="\d+" second|pair\.html first)="{token}"', book)]
    for c, w in chapter_map():
        cp, wp = ROOT / "_chapters" / f"{c}.md", ROOT / w
        if c == "postscript":
            continue
        if a.diff and a.diff != c:
            continue
        if not cp.exists() or not wp.exists():
            print(f"{c:32} missing"); differ += 1; continue
        web, prt = words(wp.read_text(encoding="utf-8")), words(cp.read_text(encoding="utf-8"))
        for note in notes:                                  # printed under a full-page photograph instead
            size = len(note)
            at = next((i for i in range(len(web) - size + 1) if web[i:i + size] == note), None)
            if at is not None and not any(prt[i:i + size] == note for i in range(len(prt) - size + 1)):
                start = next((i for i in range(at - 1, max(at - 5, -1), -1) if web[i] == "awalkaday"), at)
                del web[start:at + size]
                found.add(tuple(note))
        ops = [o for o in difflib.SequenceMatcher(None, web, prt, autojunk=False).get_opcodes() if o[0] != "equal"]
        if ops:
            differ += 1
            print(f"{c:32} {len(ops)} place(s)  <- {w}")
        if a.diff:
            for _, i, j, k, l in ops:
                print(f"  ...{' '.join(web[max(0, i-5):i])}\n      web:   {' '.join(web[i:j]) or '-'}\n      print: {' '.join(prt[k:l]) or '-'}")
    if not a.diff and len(found) < len(notes):
        print("a note in _data/photo_notes.yml differs from its web page")
    print(f"\n{differ} of {1 if a.diff else len(chapter_map())} chapters differ in wording from their web page")


def cmd_toc(a):
    summary = set(re.findall(r"\]\(([^)]+\.md)\)", (ROOT / "SUMMARY.md").read_text(encoding="utf-8")))
    toc = set(re.findall(r"url:\s*(\S+)", (ROOT / "_data" / "toc.yml").read_text(encoding="utf-8")))
    mapped = {w for _, w in chapter_map()}
    imp = (ROOT / "impression.md").read_text(encoding="utf-8")
    included = set(re.findall(r"include_relative _chapters/([\w\-]+)\.md", imp))
    pages = {p for p in summary}
    print("SUMMARY.md pages not in chapters-map:", sorted(p for p in pages if p not in mapped and p != "README.md") or "none")
    print("chapters-map pages not in SUMMARY.md:", sorted(mapped - pages) or "none")
    slug = lambda p: re.sub(r"(/README)?\.md$", "", p) if p != "README.md" else "/"
    print("SUMMARY.md pages missing from _data/toc.yml:", sorted(p for p in pages if slug(p) not in {t.strip("/") or "/" for t in toc} and slug(p) != "/") or "none")
    print("chapters in the map but not printed (impression.md):", sorted({c for c, _ in chapter_map()} - included) or "none")
    print("chapters printed but not in the map:", sorted(included - {c for c, _ in chapter_map()}) or "none")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest="cmd", required=True)
p = sub.add_parser("incoming"); p.add_argument("--ref", default="origin/book"); p.add_argument("--patch", action="store_true"); p.set_defaults(f=cmd_incoming)
p = sub.add_parser("drift"); p.add_argument("--diff"); p.set_defaults(f=cmd_drift)
p = sub.add_parser("toc"); p.set_defaults(f=cmd_toc)
a = ap.parse_args(); a.f(a)
