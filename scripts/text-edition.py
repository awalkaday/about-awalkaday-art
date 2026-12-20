#!/usr/bin/env python3
"""
Write the text-only edition of the book, /llms-full.txt, from the built web pages.

    bundle exec jekyll build && python3 scripts/text-edition.py          # writes _site/llms-full.txt
    python3 scripts/text-edition.py --site /tmp/site --out /tmp/book.txt

The address is printed in the Imprint of every PDF ("Text-only Edition"), so it must always exist. The file is plain
text with light Markdown, for people, screen readers and language models. Every photograph stands there with its name
and its spoken description (_data/photo_alt.yml); the Postscript lists all 263. Pages follow _data/toc.yml.
deploy.yml runs this after each build; the file is not committed. Standard library only.
"""
import argparse, csv, datetime as dt, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = list(csv.DictReader((ROOT / "_data" / "tokens.csv").open(encoding="utf-8")))
NAME = {r["token_id"]: r["name"] for r in TOKENS}
ALT = dict(re.findall(r'(?m)^"(\d+)": "(.*)"$', (ROOT / "_data" / "photo_alt.yml").read_text(encoding="utf-8")))
VOID = {"img", "br", "hr", "source", "input", "meta", "link", "wbr"}
BLOCK = {"p", "div", "figure", "figcaption", "ul", "ol", "table", "section", "aside", "article", "blockquote", "h1", "h2", "h3", "h4", "h5", "tr", "li", "pre"}
SKIP = {"nav", "script", "style", "svg", "button", "iframe", "noscript"}


class Page(HTMLParser):
    """The <article> of one page as a list of text blocks."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.line, self.prefix = [], "", ""
        self.inside = self.skip = self.pre = 0
        self.links, self.lists, self.marks = [], [], []
        self.figure = None

    def flush(self):
        text = self.line if self.pre else re.sub(r"[ \t\u00a0]+", " ", self.line)
        text = text.strip("\n") if self.pre else "\n".join(x.strip() for x in text.split("\n") if x.strip()).strip()
        text = re.sub(r"\*\*\s*\*\*|__", "", text)
        if text.strip(" |"):
            self.out.append(self.prefix + text)
        self.line, self.prefix = "", ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "article":
            self.inside += 1
        if not self.inside:
            return
        if self.skip or tag in SKIP or "sr-only" in (a.get("class") or ""):
            if tag not in VOID:
                self.skip += 1
            return
        if tag in BLOCK:
            if not (self.lists and tag == "p"):                 # a paragraph inside a list item stays on its line
                self.flush()
        if tag == "img":
            token = a.get("data-token")
            alt = (a.get("alt") or "").strip()
            if token in NAME:
                self.figure = NAME[token]
                self.out.append(f"[Photograph {NAME[token]}: {ALT.get(token, alt)}]")
            elif alt:
                self.out.append(f"[Image: {alt}]")
        elif tag == "br":
            self.line += "\n"
        elif tag == "span":                                     # exhibition marks stand on lines of their own
            self.marks.append("\n" if "exhibition-mark" in (a.get("class") or "") else "")
            self.line += self.marks[-1]
        elif re.fullmatch(r"h[1-5]", tag):
            self.prefix = "#" * int(tag[1]) + " "
        elif tag == "pre":
            self.pre += 1
        elif tag in ("ul", "ol"):
            self.lists.append(0 if tag == "ol" else None)
        elif tag == "li":
            if self.lists and self.lists[-1] is not None:
                self.lists[-1] += 1
                self.prefix = f"{self.lists[-1]}. "
            else:
                self.prefix = "- "
        elif tag in ("td", "th"):
            if self.line.strip():
                self.line += " | "
        elif tag == "del":
            self.line += "~~"
        elif tag == "a":
            self.links.append((a.get("href") or "", len(self.line)))

    def handle_endtag(self, tag):
        if not self.inside or tag in VOID:
            return
        if self.skip:
            self.skip -= 1
            return
        if tag == "a" and self.links:
            href, at = self.links.pop()
            text = self.line[at:].strip()
            if href.startswith(("http", "mailto:")) and text and len(self.line) >= at:
                shown = re.sub(r"^(https?://|mailto:)(www\.)?", "", href).rstrip("/")
                self.line = self.line[:at] + (f"<{href}>" if shown == text.rstrip("/") else f"{self.line[at:].rstrip()} <{href}>")
        elif tag == "span" and self.marks:
            self.line += self.marks.pop()
        elif tag == "del":
            self.line += "~~"
        elif tag == "pre":
            self.flush()
            if self.out:
                self.out[-1] = "```\n" + self.out[-1] + "\n```"
            self.pre -= 1
        elif tag in ("ul", "ol"):
            self.flush()
            if self.lists:
                self.lists.pop()
        elif tag == "figcaption":
            if self.figure and self.line.strip() == self.figure:   # the name already stands with the description
                self.line = ""
            self.flush()
            self.figure = None
        elif tag in BLOCK:
            if not (self.lists and tag == "p"):
                self.flush()
        if tag == "article":
            self.inside -= 1

    def handle_data(self, data):
        if self.inside and not self.skip:
            self.line += data if self.pre else re.sub(r"\s+", " ", data)


def toc():
    """(title, url) of every page, in the order of the web menu."""
    text = (ROOT / "_data" / "toc.yml").read_text(encoding="utf-8")
    return re.findall(r'- title:\s*"?(.*?)"?\s*\n\s*url:\s*(\S+)', text)


def postscript():
    rows = sorted(TOKENS, key=lambda r: (r["date"], int(r["token_id"])))
    out, year = ["# POSTSCRIPT", "The 263 digital photographs with names, dates of publication, places and WALK token identifiers."], ""
    for r in rows:
        if r["date"][:4] != year:
            year = r["date"][:4]
            out.append(f"## {year}")
        day = dt.date.fromisoformat(r["date"])
        out.append(f"{r['name']}, {r['location']}, {day.day} {day:%B %Y}, token {r['token_id']}\n{ALT.get(r['token_id'], '')}".strip())
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", default=str(ROOT / "_site"))
    ap.add_argument("--out")
    a = ap.parse_args()
    site, pages, missing = Path(a.site), [], []
    for title, url in toc():
        if url.strip("/") == "postscript":
            pages.append(postscript())
            continue
        f = site / url.strip("/") / "index.html" if url != "/" else site / "index.html"
        if not f.exists():
            missing.append(url)
            continue
        p = Page()
        p.feed(f.read_text(encoding="utf-8"))
        p.flush()
        blocks = p.out
        if not any(b.startswith("# ") for b in blocks[:3]):
            blocks.insert(0, f"# {title}")
        pages.append(blocks)
    if missing:
        sys.exit("pages of _data/toc.yml not found in the build: " + ", ".join(missing))
    text = ("\n\n" + "-" * 40 + "\n\n").join("\n\n".join(b) for b in pages) + "\n"
    item = r"(?:- |\d+\. )"
    text = re.sub(rf"(?m)^({item}.*)\n\n(?={item})", r"\1\n", text)                  # list items close together
    text = re.sub(r"(?m)^([^\n]+ \| [^\n]+)\n\n(?=[^\n]+ \| )", r"\1\n", text)        # and table rows
    out = Path(a.out) if a.out else site / "llms-full.txt"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}: {len(pages)} pages, {len(text.split())} words, {text.count('[Photograph ')} photographs in the text")


if __name__ == "__main__":
    main()
