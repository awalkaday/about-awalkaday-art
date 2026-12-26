# Walking Memories (printlab)

Open-source artist's book by Chris-Armel Iradukunda (daqhris): a web book and a 210 mm square PDF from one Jekyll repo.
Full guide: `.github/README.md`. Read only the section you need.

## Direction
- The edition is a **screen-first PDF**. A printed book comes later.
- `book` (GitBook) is the master for wording. `printlab` is ahead of it for now, and its changes may be fed back by hand.
  Print-only wording is experimental until the final edition.
- Roadmap, one small pull request per step: repairs (v0.1.0), text (v0.2.0), photobook layout (v0.3.0), web pages (v0.4.0), descriptions and notes (v0.5.0), corrections (v0.5.1), story first and new selection of photographs (v0.6.0), second review (v0.7.0), grey guide pages and new openings (v0.8.0), p. 66 restored (v0.8.1), third review (v0.8.2), more of the walks (v0.8.3), the name made visible (v0.8.4), the network's clock (v0.8.5), final (v1.0.0).
- All 263 photographs should eventually appear: full pages, between chapters, or in a visual index.

## Rules
- Branch from `printlab`; never push to it. A merge publishes the live site at once. The artist merges.
- The text is autobiographical. Do not reword it without being asked; propose changes instead.
- Four tones, each with a meaning: white (photographs, story), cover grey (covers, parts, Reading Guide), light grey `#EDEEEA` (Imprint and Catalogue, the way out), black (life interrupted: the burned room after X (Twitter) and the pause before Project Inception, nowhere else).
- One measure: running text is 125 mm wide at 10.5 pt, set against the spine; the outer 45 mm (and 6 mm of the outer margin) is a column for single photographs at 46 mm (`section.chapter.measure`, `print.css` end). A photograph and its note travel together in `div.inset-note`; a two-photo row goes to the column with `photo-row side`. Link cards and code stay at the text's width. Designed pages (synopsis, parts, Imprint, Catalogue, Postscript, Appendix) have no `measure` class; a full page inside a measured chapter (the black newspaper page in X) cancels the column with a negative margin.
- Running heads: part title on left pages, chapter title on right pages, `first-except` so openings stay clean. Each chapter `<section>` opens with `<span class="part-mark">` (its part, or "Walking Memories"); Paged.js keeps one selector per string name.
- Floats that do not fit at the foot of a page take the following text with them (Paged.js): anchor a column photograph early in its chapter, and check short pages after every change.
- A full-page photograph with a printed note is shown at 180 mm (class `has-note`), so the note sits under its white margin; without a note it stays 210 mm.
- Print must stay recognisable next to the web version. Notes: black line, "→", grey label (a lighter grey than the covers), photo name in bold and printed once.
- No colour, in print and on the web: pictures outside the series use grey copies from `assets/mono/` (`scripts/mono.py`). Never convert the 263.
- Spoken descriptions (alt text) live in `_data/photo_alt.yml`, by token; after a change run `python3 scripts/photo-alt.py`. Describe what can be seen, plainly, without comment. Never invent a memory or a feeling; name a place only when the artist names it. For a photograph placed in a chapter, read the sentence beside it first: the placement is deliberate.
- Printed notes (`photo-note`) are written together with the artist: propose the text, and print it only after he agrees.
- Photograph names are written with a hyphen (`awalkaday 251-2022`), as in the token register, everywhere in print and on the web; en dashes only for ranges.
- Names and dates of photographs are those of publication, not of the moment they were taken (bare trees in June are no mistake). Do not date memories.
- Settled by the artist: the cover keeps "2017–2024" (the first draft, the hackathon and the end of the journey, not the last photograph), "Draft edition" until he gives the green light, the ISBN sentence as it is, and the passage about a former partner in "Blockchain Records". Do not propose changes to these.
- Keep the PDF at 128 pages: a new page takes the place of another one.
- Photographs are shown whole: never cropped, retouched or enlarged beyond their size. The white margin around them is part of the photograph: never cut it, not even to show the picture larger. Token ID is the key, not the photo name.
- `README.md` and `SUMMARY.md` belong to GitBook. Do not edit them here.
- Never re-run `scripts/archive/` or `scripts/remigrate-from-book.py`.

## Where things are
- Print: `impression.md` (order, covers) includes `_chapters/*.md`; layout in `assets/css/print.css`.
- Photobook pages: `_includes/plate.html`, `quiet.html`, `walk.html`, `visual-index.html`, placed in `impression.md`. How-to: guide, section 3.
- Tokens: `_data/tokens.csv` (263, settled: no clones). Both Postscripts are the visual index made from it: `photo-index.html` (web), `visual-index.html` (print). GitBook's old table is kept in `data/register.md`.
- The button at the top of every web page opens `/pdf/` (`_layouts/pdf.html`), which shows the newest released PDF; `scripts/fetch-pdf.py` puts it on the site at each deployment. Never commit the PDF.
- Web counterparts of the book's layout, in `screen.css`: `photo-row`, `photo-note`, `labelled`, `part-contents.html`, and `body_class: part` for grey part pages.
- Web: root and sub-folder `*.md`; layout in `assets/css/screen.css`. `data/chapters-map.csv` pairs web and print.

## Do not read whole (large, little to learn)
`data/register.md`, `photographs.json`, `_data/tokens.csv`, `data/photos.csv`, `assets/js/paged.polyfill.js`. Use grep or a script.

## Build and check
```bash
bundle exec jekyll build --baseurl "" && python3 -m http.server 4000 --directory _site &
node scripts/make-pdf.js http://localhost:4000/impression/ /tmp/out.pdf --placeholder --strict
python3 scripts/check-pdf-links.py /tmp/out.pdf
python3 scripts/plates.py --check
python3 scripts/contact-sheets.py /tmp/out.pdf /tmp/sheets     # look at the pages before and after
```

## Paged.js traps
- Keep selectors with `target-counter()` plain: with `:has()` the render never finishes.
- Do not scope forced page breaks to `<body>` classes; they are dropped silently.
- Chained `break-*: avoid` rules push whole blocks to the next page. After any change, compare page counts and sheets.
- A code block cut by a page break can lose a line (it happened to "BEGIN PGP SIGNATURE"). Split long blocks at a blank line.
