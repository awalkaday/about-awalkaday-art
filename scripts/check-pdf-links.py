#!/usr/bin/env python3
"""Check every link in a rendered PDF. Exit code 1 when one cannot work.

    python3 scripts/check-pdf-links.py walking-memories.pdf [--summary out/summary.md]

Fails on:
  * links to the build server (localhost): a relative link in a print chapter,
    e.g. [x](ethereum.md), turns into one. Use the section id from impression.md
    instead: [x](#evolution-ethereum).
  * web addresses that are not http(s) or mailto
  * internal links whose target is not in the book

Outside websites are counted, not visited: a slow server must not break a build.
Needs: pip install pypdf
"""
import argparse
import collections
import sys
from urllib.parse import urlsplit

from pypdf import PdfReader
from pypdf.generic import ArrayObject

LOCAL = {"localhost", "127.0.0.1", "0.0.0.0", "::1"}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pdf")
    ap.add_argument("--summary", help="append a short Markdown report to this file")
    args = ap.parse_args()

    pdf = PdfReader(args.pdf)
    names = set(pdf.named_destinations)
    pages = {p.indirect_reference.idnum for p in pdf.pages}
    bad, hosts, internal = [], collections.Counter(), 0

    for number, page in enumerate(pdf.pages, 1):
        for ref in page.get("/Annots") or []:
            note = ref.get_object()
            if note.get("/Subtype") != "/Link":
                continue
            action = note["/A"].get_object() if "/A" in note else {}
            if "/URI" in action:
                url = str(action["/URI"])
                parts = urlsplit(url)
                if parts.scheme == "mailto":
                    continue
                if parts.scheme not in ("http", "https") or not parts.hostname or parts.hostname in LOCAL:
                    bad.append((number, url))
                else:
                    hosts[parts.hostname] += 1
                continue
            dest = note.get("/Dest", action.get("/D"))
            dest = dest.get_object() if dest is not None else None
            if isinstance(dest, ArrayObject):
                ok = getattr(dest[0], "idnum", None) in pages if dest else False
            else:
                ok = dest is not None and str(dest) in names
            internal += ok
            if not ok:
                bad.append((number, f"internal link with no target: {dest}"))

    lines = [f"- links: {sum(hosts.values())} to {len(hosts)} websites, {internal} inside the book, "
             f"{len(bad)} broken"]
    lines += [f"  - p{n}: `{u}`" for n, u in bad]
    print("\n".join(lines))
    if args.summary:
        with open(args.summary, "a", encoding="utf-8") as f:
            f.write("\n" + "\n".join(lines) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
