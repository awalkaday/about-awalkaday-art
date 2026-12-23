# Walking Memories v0.8.1: curator's report (third round)

Reviewer role: curator of contemporary art and photography, acquiring artists' books for a museum library and programming exhibitions. Proposals are numbered K.

## 1. Fresh look

The book now does what few photobooks about exile manage. It offers the photographs as **evidence that was never asked for**. "Parallel Pathways" (p. 5) states the argument in one breath ("The art practice produced that evidence without knowing it was needed. The asylum procedure consumed it without knowing it existed."), and p. 19 gives it its object: "each picture carries its own receipt". That reframes blockchain minting and git commits as a counter-archive to the asylum file, not as a market event, and it is the book's real contribution to photography, exile and blockchain-art practice.

The cover pun survives every reading. It says "Sans Papier": without papers, and without paper, a screen-first book. The 263 photographs are all there, and the four photo sequences (pp. 14, 42, 72, 96) read like a photobook.

The weakness is the outer frame. A library, a museum registrar, a press or a collector cannot pull the facts they need from the Imprint, Catalogue and back cover:
- no edition record or way to cite the book;
- no object data for the series or for the Venice print;
- no exhibition history, and Venice appears only as a caption;
- no statement of what a token holder acquires;
- third-party material (a newspaper spread, a sculpture, state emblems, logos, template code) appears under the book's own licence without being set apart.

In the middle chapters (Toolkit, Platforms), the argument thins into a chronology of services. The ending (p. 94) returns to Time, not to the two pathways.

## 2. Keep

- **Cover, p. 1:** "Ceci ~~n'~~ est ~~pas~~ un Livre d'Artiste Sans Papier." The strike-through gives two titles at once, a Magritte negation and its undoing. It is the best single gesture in the book.
- **p. 5 "Parallel Pathways"**: "one civic and contested, one digital and immutable". This is the thesis. Do not dilute it.
- **p. 19:** "issued by him, on that day, open to anyone who looks." This is the clearest account anywhere of what an on-chain photograph can mean for a person without papers.
- **ISBN couplet, p. 100** (settled): an imprint that turns its own missing identifier into content.
- **Acknowledgments, pp. 104–105:** "Political Asylum Overseers" and "Terrestrial Land Ruler", placed among friends and schools. This is institutional critique done through the form of an acknowledgments page. Keep the headings exactly.
- **The prime-number note, p. 107:** "the collection resists administrative subdivision." A catalogue table that ends on an argument.
- **The visual index, pp. 116–124:** name, public date, place and token for all 263 photographs. It is the core of a catalogue raisonné. Keep the token number on every entry.
- **p. 16:** the caption page for 345–2021 ends with "token 133". It is the only plate caption that carries its token, and the right model.
- **p. 66:** the BRUZZ spread on black, credited to the newspaper and to the photographer Bart Dewaele. A document correctly sourced.
- **p. 111–112:** the PGP-signed fund statement reproduced whole. It is a primary document, not an illustration.
- **The one-sentence licences, p. 101:** plain and usable.

## 3. Proposals

### K1. An edition record on the Imprint
- **Page(s):** 100
- **Now:** Licences, the text-only edition, Copyrights, then "Draft edition: v0.8.1". The page has no title-and-subtitle line, no size or extent, no source for this exact edition, and no way to cite it.
- **Proposed:** below "Text-only Edition: …" and above the walker logo, add a block in the same style:
  > **Title:** Walking Memories — Ceci n'est pas un Livre d'Artiste Sans Papier
  > **Edition:** Draft edition v0.8.1, 2026 · 128 pages · 210 × 210 mm · PDF · English
  > **Source of this edition:** github.com/awalkaday/about-awalkaday-art, release v0.8.1
  > **How to cite:** Iradukunda, Chris-Armel (daqhris). *Walking Memories.* Draft edition v0.8.1. Self-published, Belgium, 2026. printlab.awalkaday.art

  Generate the version number from the build, as now. The ISBN couplet stays exactly as it is.
- **Why:** A library catalogues from the imprint. Today the edition can only be inferred, and p. 6 points to the `book` branch, which is not the source of this PDF. The repository already has a CITATION.cff with this information; the book should print it.
- **Weight:** must
- **Cost:** none. It fits in the space above the logo on p. 100.

### K2. Ownership in a WALK token stated plainly
- **Page(s):** 101 (Online Shop)
- **Now:** "If this book has moved you, the photographs that sparked it are available as collectible tokens. … Your collection supports the artist and keeps his artworks alive."
- **Proposed:** keep both sentences, and add after them:
  > A WALK token is the certificate of one photograph on Ethereum (contract 0xE31801C2E58b151C3deD2cB29dA56147b7f27eB1, one token per photograph, numbered as in the Postscript). It does not carry the copyright: for collectors as for every reader, the photographs stay under CC BY-NC-ND 4.0.

  The artist should first confirm that no other holder licence (Manifold or marketplace terms) applies. If one does, name it here instead.
- **Why:** This is the first question any collector or acquisitions committee asks. Without it, the shop paragraph reads as an appeal, not an offer.
- **Weight:** must
- **Cost:** none. p. 101 has half a page free.

### K3. Third-party material set apart from the book's licence
- **Page(s):** 101 (inside the licence box, after the "Source code" paragraph)
- **Now:** "Photographs and writings (CC BY-NC-ND 4.0) …" covers, by default, everything that is not code. The book also reproduces:
  - the BRUZZ spread (p. 66);
  - Nat Neujean's sculpture (p. 109);
  - logos, badges and state emblems (pp. 51–52, 102–105, including the royal arms and the CGRS and CCE logos);
  - gallery template code (pp. 61–62);
  - Manifold's contract template (pp. 67–69).
- **Proposed:** add one paragraph:
  > **Not covered by these licences:** the BRUZZ newspaper pages (p. 66; photograph by Bart Dewaele), the sculpture *The Daughters of Water* by Nat Neujean (p. 109), the gallery template code (pp. 61–62), the contract template by Manifold (pp. 67–69), and all logos, badges and emblems (pp. 51–52, 102–105). They belong to their owners and appear here as records of a relation, not as endorsements.

  Before any printed edition, also get written permission from BRUZZ and from the photographer for p. 66. Check with the sculptor's rights holders and with the use of the royal arms whether reproduction in a sold book needs consent, and keep the answers in the repository.
- **Why:** A press or museum lawyer will stop at this page first. One paragraph removes the ambiguity without removing anything.
- **Weight:** must
- **Cost:** none. The licence box grows by three lines on a half-empty page.

### K4. The Venice caption: one structure, and the object it shows
- **Page(s):** 102 (caption under 91-2022) and 128 (back cover)
- **Now:** p. 102: "Shown at the Solidarity Burundi Pavilion, within Domus Diasporica · 61st Venice Biennale Arte · 9 May – 22 Nov 2026 / Bosnia and Herzegovina Pavilion, Palazzo Malipiero, Venice". The second line floats, and a reader cannot tell whether two pavilions are meant. p. 128: "Shown at the Solidarity Burundi Pavilion, 61st Venice Biennale Arte, 2026", without "within Domus Diasporica".
- **Proposed:**
  - p. 102:
    > awalkaday 91-2022 · black-and-white print, 300 × 300 mm, dark grey fabric mat
    > Shown at the Solidarity Burundi Pavilion, within Domus Diasporica, in the Bosnia and Herzegovina Pavilion, Palazzo Malipiero · 61st Venice Biennale Arte, 9 May – 22 Nov 2026
  - p. 128:
    > Shown at the Solidarity Burundi Pavilion, within Domus Diasporica · 61st Venice Biennale Arte, 2026

  The print data is already in `_data/exhibition.yml`; the include only needs to show it. The settled phrase is unchanged; only the host and the object are added.
- **Why:** Venice is the work's only institutional showing as a physical object, and a registrar needs medium, size and venue in one line. The nesting (a pavilion hosted inside another) is unusual and has to be spelled out.
- **Weight:** must
- **Cost:** none. One more line on each page.

### K5. An exhibition and showing history on the blank p. 126
- **Page(s):** 126 (now an empty white page)
- **Now:** Exhibitions are scattered: MONOLITH Gallery (p. 46), the oncyber hall (p. 62), the Hectolitre residency (p. 105), Venice (p. 102). Nowhere are they listed.
- **Proposed:** set on p. 126, in the Imprint's style, headed **Shown and kept**:
  > 2017–2022 · Instagram, @walk.day — 454 photographs, published one walk at a time
  > 2021– · awalkaday.art — web gallery of the 263, in random order
  > 2022, July · MONOLITH Gallery, Sellen Hall (virtual) — selected photographs
  > 2023, February · Ethereum — 263 WALK tokens, contract awalkaday.art
  > 2024– · oncyber.io/awalkaday.art — 3D exhibition hall, 24 photographs
  > 2024– · book.awalkaday.art (GitBook) — the online artist's book
  > 2025–2026 · Hectolitre — artist-in-residence while editing this book
  > 2026, 9 May – 22 Nov · Solidarity Burundi Pavilion, within Domus Diasporica · 61st Venice Biennale Arte — awalkaday 91-2022

  The artist should add any showing the book does not mention.
- **Why:** Every acquisition file and wall-text request starts with this list. The book holds all the facts but makes the reader assemble them.
- **Weight:** should
- **Cost:** none. It replaces a blank page, so the book stays at 128 pages.

### K6. How to read a name and a token
- **Page(s):** 107 (below the prime-number note)
- **Now:** No page explains the decimals (154.3, 154.6, 325.5) or the names used twice (325–2017 for tokens 109 and 114; 326.5–2017 for 111 and 112; 340–2021, 15–2022, 151–2022). Nothing says why token 1 is 158.5–2021.
- **Proposed:** add a short note in the same grey box style:
  > A name gives the day of the year and the year of publication. When one day gave more than one photograph, a decimal follows the day (154.3, 154.6). Where two photographs share a name, the token number tells them apart. Tokens are numbered in the order of minting, not of the walks.
- **Why:** In a catalogue raisonné, the identifier must be unambiguous. The rule that "token ID is the key" is the artist's, but the reader is never told.
- **Weight:** should
- **Cost:** none. p. 107 is half empty.

### K7. Object data for the series
- **Page(s):** 106 (Catalogue, under its subtitle)
- **Now:** "Lists accounting for the number of all tokenized photographs, split into three categories, and arranged by location, year and season". The page has counts, and no medium.
- **Proposed:** add one line under the subtitle:
  > Each work: digital photograph made on a smartphone, turned to black and white in Snapseed, set square in a wide white border, stripped of its metadata; published on Instagram; minted on Ethereum as an ERC-721 WALK token (February 2023); file kept on Arweave.

  Every part of this is already stated on pp. 38–39, 67 and 103.
- **Why:** This is the "medium" line every catalogue entry, loan form and wall label needs. Today it is spread across three chapters.
- **Weight:** should
- **Cost:** none.

### K8. Say what share of the work the 263 are
- **Page(s):** 19
- **Now:** "Near the physical endpoint of the digital odyssey, a select number of snapshots were assigned unique names and identification tokens…"
- **Proposed:** "Near the physical endpoint of the digital odyssey, 263 of the 454 snapshots shown on Instagram were assigned unique names and identification tokens…"
- **Why:** p. 58 gives 454, and p. 46 tells of lost originals. Putting the two numbers together on the page that defines the series tells a curator exactly what the series is: a recovered selection, not the whole practice.
- **Weight:** should
- **Cost:** none.

### K9. Walking and date-keeping among the precedents
- **Page(s):** 13 (list of precedents)
- **Now:** The precedents are literary and political: Caesar, de Gaulle, Adams, Sebald, Stein, Du Bois, Afrofuturism. None comes from art, photography or walking.
- **Proposed:** add two entries in the same format, after Sebald:
  > **On Kawara** painted the date of each day he worked, and mailed postcards saying the hour he got up: a life kept as timestamps.
  > **Richard Long** and **Hamish Fulton** made the walk itself the work; the photograph stayed behind as its receipt.
- **Why:** A walk a day, a name that is a day of the year, a public timestamp: these are the lineages a curator will place the work in. Naming them puts the book in that conversation instead of leaving it to critics.
- **Weight:** should
- **Cost:** none if it fits on p. 13. If not, the box at the foot moves to the next line; check the page.

### K10. Credit for the production, AI and typefaces
- **Page(s):** 100
- **Now:** "Typeset and coded with `claude` , directed by `daqhris`". No typefaces are named.
- **Proposed:**
  > Typeset and coded with Claude (Anthropic), directed by daqhris; editorial proposals and the spoken descriptions of the photographs drafted with Claude, chosen and approved by the artist.
  > Set in Newsreader, Libre Franklin and Fira Mono (SIL Open Font License).

  The artist should adjust the first sentence to the exact share of the work. The fonts are the ones embedded in the PDF.
- **Why:** Institutions now ask for an exact statement of AI involvement, and an open-source book should credit its open fonts. A precise line protects the artist's authorship better than a vague one.
- **Weight:** should
- **Cost:** none.

### K11. Credit for the gallery template
- **Page(s):** 61 (code card)
- **Now:** "awalkaday-art/tree/master/assets/js/main.js", then code ("// Main.", "// Thumbs.") that looks like an HTML5 UP template by AJ (@ajlkn). AJ is thanked only among "Caregiving Friends & Groups" (p. 102).
- **Proposed:** the code card title becomes:
  > awalkaday-art/tree/master/assets/js/main.js — after a template by AJ (@ajlkn), HTML5 UP, CC BY 3.0

  The artist should confirm the template's name and licence in the gallery repository first.
- **Why:** If it is CC BY, the attribution is a licence condition, not a courtesy, and the book prints the code.
- **Weight:** should
- **Cost:** none.

### K12. A persistent identifier and archive deposit for v1.0.0
- **Page(s):** outside the book, then one line on p. 100
- **Now:** The only identifiers are a version string and web addresses. The ISBN is absent by design (settled).
- **Proposed:** at v1.0.0:
  - publish the GitHub release through Zenodo, which gives a DOI without an ISBN;
  - deposit the PDF and the text-only edition at the Internet Archive;
  - snapshot every link in the book in the Wayback Machine.

  Then add on p. 100, under the ISBN couplet:
  > DOI: 10.5281/zenodo.[number] · Links checked [date]
- **Why:** A library can catalogue and keep a born-digital book only through a persistent identifier. A DOI fits the book's own logic (a public receipt that is not a state document) and leaves the ISBN couplet intact.
- **Weight:** should
- **Cost:** none.

### K13. Name the photo sequences in the Reading Guide, and fix its order
- **Page(s):** 20–21
- **Now:** "READING GUIDE → FRONT-2 · 20" is listed before "Introduction to the Photo Series → 19", although the Guide now follows the Introduction. The four photo sequences are not listed.
- **Proposed:**
  - move the line "READING GUIDE → FRONT-2 · 20" to just after "Introduction to the Photo Series → 19";
  - at the foot of p. 21, add:
    > **Walks** · Six days in Namur → 14 · Bastogne → 42 · Nights in Namur → 72 · Brussels → 96
- **Why:** A photobook's contents should show where its photographs live. These sequences are the work's strongest pages, and a reader or exhibition-maker should be able to find them.
- **Weight:** should
- **Cost:** none. p. 21 has room.

### K14. A short biography for curators, on the Contact page
- **Page(s):** 99
- **Now:** An unlabelled Instagram link card, one paragraph about inboxes, and an e-mail address. Two-thirds of the page is empty.
- **Proposed:** below the e-mail address, add a heading **About the artist** and:
  > Chris-Armel Iradukunda (daqhris), born in Burundi in 1992, studied computer engineering in Beijing until 2016 and has lived in Belgium since that winter. A photographer, coder and performer, he made awalkaday (2017–2022), 263 black-and-white photographs of walks, published on Instagram, a web gallery and Ethereum. He lives and works in Belgium.

  Also give the Instagram link card a label that says what the post is, as the other cards do.
- **Why:** Every loan, wall text and catalogue entry needs a short biography. Today it has to be pieced together from pp. 30, 89 and 90. These facts are all in the book.
- **Weight:** should
- **Cost:** none.

### K15. The Synopsis says "online" in a PDF
- **Page(s):** 6
- **Now:**
  - "The online book is bound with a toolkit used since day one…"
  - "It's the online culmination of an eight-year project by an exiled artist, pioneering a digital artwork that integrates all timestamped drafts into one open-source and free edition."
  - "Source Code: github.com/awalkaday/about-awalkaday-art/tree/book"
- **Proposed** (print-only wording):
  - "This book is bound with a toolkit used since day one…"
  - "It is the culmination of an eight-year project by an exiled artist: a digital artwork that keeps all its timestamped drafts in one open-source and free edition."
  - "Source Code: github.com/awalkaday/about-awalkaday-art"
- **Why:** The PDF, and later the printed copy, is the object being acquired. "Pioneering" is a claim a curator will want to make, not read. And the `tree/book` link points to the GitBook branch, not to the source of this edition.
- **Weight:** could
- **Cost:** none.

### K16. Prepare the printed edition's colophon now
- **Page(s):** 101, and a print specification kept in the repository
- **Now:** "Draft PDF editions are published on GitHub. There is no print, e-book or tokenized version available yet."
- **Proposed:**
  - Write a print specification for the workshop: trim 210 × 210 mm, 128 pp. (8 signatures of 16), paper, binding, edition size, numbering and signing.
  - Order a proof of the three tones that carry meaning: cover grey, light grey and the black spread on pp. 28–29.
  - For the printed edition, replace the first sentence on p. 101 with:
    > Printed by [printer], [city], on [paper], in an edition of [n] copies, of which [m] numbered and signed. Draft PDF editions remain on GitHub.
- **Why:** Collectors and libraries buy numbered, described editions. Tone accuracy matters more here than in most photobooks, because the four tones carry meaning and a printer will not know that.
- **Weight:** should
- **Cost:** none.

### K17. Links in the printed edition
- **Page(s):** all link cards (for example pp. 7, 9, 11, 46, 50, 61, 67, 108)
- **Now:** Full URLs are printed in grey inside boxes. Some run over three lines (pp. 46, 67, 108).
- **Proposed:** for the printed edition only, replace each long URL with a short stable address under awalkaday.art (for example awalkaday.art/l/46a) that redirects to the original and is archived (see K12). Print a full list of the original links on p. 126 under K5, or in the text-only edition.
- **Why:** A link longer than a line cannot be typed from paper, and platform links age fast. The book's claim to permanence should not depend on them.
- **Weight:** could
- **Cost:** none.

### K18. "Belgian regions" and Metz
- **Page(s):** 19
- **Now:** "…depicting captivating sights observed in the landscapes of various Belgian regions during regular walks that began in the summer of 2017."
- **Proposed:** "…depicting captivating sights observed in the landscapes of various Belgian regions, and twice across the border in Metz, during regular walks that began in the summer of 2017."
- **Why:** The Catalogue (p. 106) and p. 39 show two photographs from Metz, France. A series definition should match its own catalogue.
- **Weight:** could
- **Cost:** none.

### K19. The judge's initials
- **Page(s):** 105
- **Now:** "Appeals to the court of Judge R.V. ('18/'19)"
- **Proposed:** "Appeals to the court ('18/'19)"
- **Why:** The CCE logo already names the court. A press's legal reader will ask to remove a judge who can be identified, and the irony of the heading does not depend on the initials.
- **Weight:** could
- **Cost:** none.

### K20. The freeCodeCamp years
- **Page(s):** 10 and 103
- **Now:** p. 10 has "Aug-Oct 2016 and Dec 2020-Feb 2021"; p. 103 has "Web Design & Development ('16, '18, '20-'21)".
- **Proposed:** align them on what the certificate shows: either p. 103 becomes "('16, '20-'21)", or p. 10 adds the 2018 period.
- **Why:** Dates in the credits are the ones a registrar copies.
- **Weight:** could
- **Cost:** none.

## 4. Score

**6.5 / 10** for the book as a work and as an object in the world.

As a work, it is strong and original. The evidence argument, the cover, the index with tokens and the ironic acknowledgments would stand in any collection of artists' books about migration and the archive. As an object in the world, it is not yet ready for an acquisitions file: no edition record or identifier, no object data, no exhibition history, rights in third-party material not set apart, and the collector's position left unstated.

What would raise it: K1–K7, all of them text on pages with free space or on the blank p. 126. They would make the framing pages as exact as the photographs' receipts, and would bring the score to 8.

**Acquisition recommendation:** acquire the v1.0.0 PDF, with its source repository, for a library's artists'-book collection as soon as it carries an edition record and a persistent identifier; defer a museum acquisition of a printed copy until the printed edition is numbered and its third-party rights are cleared.

Settled points: none seriously harms the book.
