#!/usr/bin/env python3
"""
Finish the PDF Chromium produced: navigation, metadata and reading comfort.

    python3 scripts/pdf-metadata.py out/walking-memories.pdf [--out other.pdf]

  * Bookmarks: cover, chapters, subchapters inside their part, walks, the years of the visual index.
    Built from impression.md and the links of the Reading Guide, so they follow the book.
  * Opens with the bookmarks panel, in facing pages with the cover on its own; title in the window bar.
  * Metadata twice, as the standards ask: the classic Info fields and XMP (Dublin Core, rights, licence).
  * Page labels: "Cover", the printed page numbers, "Back cover".
  * Accessibility: document language, reading order for the Tab key, a text for every link.
  * The register of the 263 photographs travels inside the file as an attachment (photographs.csv).
  * PDF 1.7, compressed and linearised ("fast web view": the first page shows before the download ends).

Tags (headings, figures with alternative text) come from make-pdf.js; pdf_structure.py repairs them.
The file declares PDF/UA-1 (accessibility) only while every photograph has a description in _data/photo_alt.yml.
Needs pikepdf (pip install pikepdf).
"""
import argparse, csv, datetime as dt, html, io, re
from pathlib import Path
import pikepdf
from pikepdf import Array, Dictionary, Name, OutlineItem, String
from pdf_structure import mark_decoration, repair_tags

ROOT = Path(__file__).resolve().parent.parent
cfg = (ROOT / "_config.yml").read_text(encoding="utf-8-sig")
get = lambda k: re.search(rf'^{k}:\s*"([^"]*)"', cfg, re.M).group(1)
BOOK = (ROOT / "impression.md").read_text(encoding="utf-8")
AUTHOR = "Chris-Armel Iradukunda (daqhris)"
LICENCE = "https://creativecommons.org/licenses/by-nc-nd/4.0/"
RIGHTS = "© Chris-Armel Iradukunda (daqhris). Photographs and writings: CC BY-NC-ND 4.0. Source code: EUPL-1.2."
KEYWORDS = ["artist's book", "photography", "walking", "Belgium", "exile", "Ethereum", "Arweave", "open source",
            "awalkaday", "daqhris", "Walking Memories"]
INDEX_FIRST, INDEX_PAGE = 24, 30                       # photographs per page, as in _includes/visual-index.html
QUIET = {"one-step-forward", "reading-guide"}           # their headings are layout, not chapters to jump to


def photos_described():
    """True when _data/photo_alt.yml describes every token of _data/tokens.csv."""
    root = Path(__file__).resolve().parent.parent
    texts = root / "_data" / "photo_alt.yml"
    if not texts.exists():
        return False
    told = set(re.findall(r'(?m)^"(\d+)": "[^"]', texts.read_text(encoding="utf-8")))
    with (root / "_data" / "tokens.csv").open(encoding="utf-8") as f:
        return {row["token_id"] for row in csv.DictReader(f)} <= told


def title_of(chapter):
    return re.search(r"(?m)^#\s+(.+)$", (ROOT / "_chapters" / f"{chapter}.md").read_text(encoding="utf-8"))[1].strip()


def read_headings(pdf):
    """Chromium's own bookmarks as {page: [(level, text, destination)]}."""
    number = {p.objgen: i for i, p in enumerate(pdf.pages)}
    found = []

    def walk(items, level):
        for item in items:
            dest = item.destination or (item.action and item.action.get("/D"))
            if isinstance(dest, (pikepdf.Array, pikepdf.Object)) and len(dest) and dest[0].objgen in number:
                found.append((level, " ".join(item.title.split()), dest, number[dest[0].objgen]))
            walk(item.children, level + 1)

    with pdf.open_outline() as outline:
        walk(outline.root, 1)
    return found


def make_outline(pdf):
    names = {str(k).lstrip("/"): v for k, v in pdf.Root.get("/Dests", {}).items()}
    number = {p.objgen: i for i, p in enumerate(pdf.pages)}
    headings = read_headings(pdf)
    chapters = re.findall(r'<section class="chapter[^"]*" id="([\w-]+)">', BOOK)
    missing = [c for c in chapters if c not in names]
    if missing:
        raise SystemExit(f"no link in the Reading Guide for: {', '.join(missing)}")
    part_of, part = {}, None
    for block in re.split(r'(?=<section class="chapter)', BOOK):
        m = re.match(r'<section class="chapter[^"]*" id="([\w-]+)">', block)
        listed = re.findall(r'<li><a href="#([\w-]+)">', block)
        if m and listed:
            part_of.update({child: m[1] for child in listed})
    start = {c: number[names[c][0].objgen] for c in chapters}
    top = lambda page: Array([pdf.pages[page].obj, Name.XYZ, 0, None, 0])
    entries, item = [], {}
    for n, c in enumerate(chapters):
        item[c] = OutlineItem(title_of(c), names[c])
        end = min([start[x] for x in chapters[n + 1:]] + [len(pdf.pages)])
        if c not in QUIET:
            inside = [h for h in headings if start[c] <= h[3] < end and h[0] == 2]
            item[c].children.extend(OutlineItem(h[1], h[2]) for h in inside)
        if c in part_of:
            item[part_of[c]].children.append(item[c])
        else:
            entries.append((start[c], item[c]))
        item[c].is_closed = True
    text = page_texts(pdf)
    for title, dates in re.findall(r'walk\.html title="([^"]+)" dates="([^"]+)"', BOOK):
        page = next((i for i, t in enumerate(text) if re.sub(r"\s", "", title + dates) in t), None)
        if page is not None:
            entries.append((page, OutlineItem(f"Walk: {title}, {dates}", top(page))))
    tokens = list(csv.DictReader((ROOT / "_data" / "tokens.csv").open(encoding="utf-8")))
    years = [t["date"][:4] for t in tokens]
    for year in sorted(set(years)):
        at = years.index(year)
        page = start["postscript"] + (0 if at < INDEX_FIRST else 1 + (at - INDEX_FIRST) // INDEX_PAGE)
        item["postscript"].children.append(OutlineItem(f"{year}: {years.count(year)} photographs", top(page)))
    entries += [(0, OutlineItem("Cover", top(0))), (len(pdf.pages) - 1, OutlineItem("Back cover", top(len(pdf.pages) - 1)))]
    with pdf.open_outline() as outline:
        outline.root.clear()
        outline.root.extend(e for _, e in sorted(entries, key=lambda e: e[0]))
    return len(entries), len(chapters)


def page_texts(pdf):
    """Text of every page without spaces (pypdf reads it; pikepdf does not extract text)."""
    from pypdf import PdfReader
    buffer = io.BytesIO()
    pdf.save(buffer)
    return [re.sub(r"\s", "", p.extract_text() or "") for p in PdfReader(buffer).pages]


def attach(pdf):
    out = io.StringIO()
    rows = csv.DictReader((ROOT / "_data" / "tokens.csv").open(encoding="utf-8"))
    fields = ["token_id", "name", "date", "location", "season", "instagram", "image_txid", "image_sha256"]
    writer = csv.DictWriter(out, fields, extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    about = "Register of the 263 photographs: token, name, date, place, Instagram post, Arweave address and SHA-256 of the original"
    spec = pikepdf.AttachedFileSpec(pdf, out.getvalue().encode("utf-8"), filename="photographs.csv", mime_type="text/csv",
                                    description=about, relationship=Name.Data)
    pdf.attachments["photographs.csv"] = spec
    pdf.Root.AF = Array([pdf.attachments["photographs.csv"].obj])


def links_and_order(pdf):
    names = {v[0].objgen: str(k).lstrip("/") for k, v in pdf.Root.get("/Dests", {}).items()}
    count = 0
    for page in pdf.pages:
        page.obj.Tabs = Name.S
        for note in page.obj.get("/Annots", []):
            if note.get("/Subtype") == Name.Link and "/Contents" not in note:
                url = note.get("/A", {}).get("/URI") if "/A" in note else None
                target = note.get("/Dest")
                note.Contents = String(str(url) if url else f"Go to {str(target).lstrip('/')}" if isinstance(target, pikepdf.Name) else "Go to page")
                count += 1
    return count


def metadata(pdf, edition=""):
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    producer = str(pdf.docinfo.get("/Producer", "Chromium"))
    pdf.docinfo["/License"] = f"Photographs and writings CC BY-NC-ND 4.0 ({LICENCE}); source code EUPL-1.2"
    pdf.docinfo["/Source"] = get("url") + "/"
    with pdf.open_metadata(set_pikepdf_as_editor=False, update_docinfo=False) as m:
        m.register_xml_namespace("http://creativecommons.org/ns#", "cc")
        m["dc:title"] = get("title")
        m["dc:creator"] = [AUTHOR]
        m["dc:description"] = get("description")
        m["dc:subject"] = KEYWORDS
        m["dc:rights"] = RIGHTS
        m["dc:language"] = ["en"]
        m["dc:publisher"] = [AUTHOR]
        m["dc:type"] = ["Text", "StillImage"]
        m["dc:source"] = get("url") + "/"
        m["pdf:Keywords"] = ", ".join(KEYWORDS)
        m["xmp:CreatorTool"] = "printlab.awalkaday.art (Jekyll, Paged.js, Chromium)"
        m["pdf:Producer"] = producer
        m["xmp:CreateDate"] = now.isoformat()
        m["xmp:ModifyDate"] = now.isoformat()
        m["xmp:MetadataDate"] = now.isoformat()
        if edition:
            m["xmpMM:VersionID"] = edition
        if photos_described():
            m.register_xml_namespace("http://www.aiim.org/pdfua/ns/id/", "pdfuaid")
            m["pdfuaid:part"] = "1"
        m["xmpRights:Marked"] = "True"
        m["xmpRights:WebStatement"] = LICENCE
        m["{http://creativecommons.org/ns#}license"] = LICENCE
    if edition:
        pdf.docinfo["/Version"] = edition
    # some readers only know the classic fields
    stamp = now.strftime("D:%Y%m%d%H%M%S+00'00'")
    pdf.docinfo["/CreationDate"], pdf.docinfo["/ModDate"], pdf.docinfo["/Producer"] = stamp, stamp, producer
    pdf.docinfo["/Title"], pdf.docinfo["/Author"] = get("title"), AUTHOR
    pdf.docinfo["/Subject"], pdf.docinfo["/Keywords"] = get("description"), ", ".join(KEYWORDS)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--out")
    ap.add_argument("--edition", default="", help="version of a release, e.g. v0.3.0")
    a = ap.parse_args()
    out = Path(a.out or a.pdf)
    tmp = out.with_suffix(".tmp.pdf")
    with pikepdf.open(a.pdf) as pdf:
        entries, chapters = make_outline(pdf)
        metadata(pdf, a.edition)
        links = links_and_order(pdf)
        repair_tags(pdf)
        decoration = mark_decoration(pdf)
        attach(pdf)
        root, last = pdf.Root, len(pdf.pages) - 1
        root.Lang = String("en")
        root.PageMode = Name.UseOutlines                # open with the bookmarks panel
        root.PageLayout = Name.TwoPageRight             # facing pages, odd pages on the right, cover alone
        root.ViewerPreferences = Dictionary(DisplayDocTitle=True)
        root.PageLabels = Dictionary(Nums=Array([
            0, Dictionary(P=String("Cover")), 1, Dictionary(S=Name.D, St=2), last, Dictionary(P=String("Back cover"))]))
        pdf.save(tmp, min_version="1.7", linearize=True, compress_streams=True,
                 object_stream_mode=pikepdf.ObjectStreamMode.generate)
    tmp.replace(out)
    with pikepdf.open(out) as pdf:
        print(f"{out}: {len(pdf.pages)} pages | PDF {pdf.pdf_version} | {out.stat().st_size / 1048576:.1f} MB | linearised: {pdf.is_linearized} | "
              f"tagged: {'/StructTreeRoot' in pdf.Root} | bookmarks: {entries} at the top level, {chapters} chapters | "
              f"links described: {links} | decoration marked: {decoration} | attached: {', '.join(pdf.attachments)}")


if __name__ == "__main__":
    main()
