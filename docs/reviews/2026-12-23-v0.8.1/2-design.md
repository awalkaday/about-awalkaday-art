# Walking Memories v0.8.1: design review (round 3)

Reviewer: photobook designer and photo editor (sequence, pairs, page, type, screens). I read every page picture, the five contact sheets, `book-by-page.txt`, and the PDF's own structure (outline, links, fonts, viewer settings).

## 1. Fresh look

v0.8.1 reads as a real photobook with a text spine. It is no longer a website printed out. Its rhythm holds across 128 pages: four eight-photograph walks spaced about 28 pages apart (pp. 14, 42, 72, 96), a plate facing every grey part opener, two black interruptions, and a visual index that closes the book. The system is consistent: one measure, an outer photo column, mono captions, grey notes and quiet running heads. The PDF is also well built for screens: two-page view, a full outline that includes the walks, and 71 internal links.

What still weakens it is mostly mechanical. The photograph's name is spelled two ways. Floats that were pushed to the next page leave runt pages (p. 81 holds three lines; pp. 51, 79 and 91 are mostly empty). One page is wholly blank (p. 126). Paragraph indents are irregular. Two or three pairs of plates have no visual rhyme. None of this needs new pages.

## 2. Keep

- **A plate facing every part opener**: 34|35, 44|45, 56|57, 74|75, 86|87. Every part begins with a photograph on the left and grey on the right. This is the book's best structural device.
- **The walks as four-up grids with one heading and a date range** (pp. 14–15, 42–43, 72–73, 96–97). Their even spacing gives the book a pulse.
- **Pairs that rhyme**: the two Bastogne tunnels (26|27); fence and grille (54|55, 197-2021 and 33-2022); the two Antwerp Central interiors (70|71); the two Brussels nights (84|85).
- **The first and last photographs of the series face each other before the index** (114|115: 315-2017 and 256-2022).
- **The ASCII walker** on both endpapers (pp. 2, 127), which reappears in the smart contract on p. 68. The book's logo turns out to be its code.
- **The quiet caption page** (p. 16): name, place, date and token, stacked alone on white, facing the donkey. It teaches the anatomy of a name just before p. 19 speaks of "its own receipt".
- **The black newspaper page** (p. 66): mono type on black, the BRUZZ spread shown whole, credit at the foot.
- **"Walk, Don't Run."** (p. 98) as the last plate before Contact.
- The running-head system (part on the left, chapter on the right, none on openings) is applied without error.
- The PDF build: `/TwoPageRight`, an outline with the walks and the index years, page labels "Cover" and "Back cover", and a tagged PDF with a language set. Keep all of it in v1.0.0.

## 3. Proposals

### D1. One spelling for a photograph's name: the hyphen
- **Page(s):** 1, 4, 14–18, 22, 24–27, 34, 37, 42–44, 48, 53–56, 60, 63, 64, 70–74, 77, 82–86, 88, 92, 95–98, 113–125, 128
- **Now:** Full-page captions, the cover, the back cover, the walks and the index print an en dash: "awalkaday 251–2022" (p. 1), "awalkaday 174–2021" (p. 18), "315–2017" (p. 116). Column captions and the text print a hyphen: "awalkaday 219-2022" (p. 7), "awalkaday 251-2022" (p. 108). So the cover photograph is spelled two ways. The book says the year is "linked by a hyphen" (p. 69), and the token register uses the hyphen ("awalkaday 315-2017").
- **Proposed:** Print every photograph name with a hyphen (U+002D), exactly as in the token register: in plate captions, the cover, the back cover, the walk grids and the visual index. Keep en dashes only for ranges ("15–20 June 2021", "2017–2024").
- **Why:** The name is the token's key, and the book itself explains the hyphen. A reader who copies "251–2022" from the cover will not find the token.
- **Weight:** must
- **Cost:** none

### D2. Never break a name or a code word at a line end
- **Page(s):** 10, 69, 79
- **Now:** p. 69 has "for example: awalkaday 185-" at a line end, with "2022." on the next line. p. 10 hyphenates the code chip as "awalka-" / "day". p. 79 has "git -depen-" with a gap after the chip.
- **Proposed:** Give inline code and photograph names `white-space: nowrap; hyphens: none` (print and screen CSS). Leave no space between a code chip and a following hyphen (p. 79: "git-dependent").
- **Why:** A split name reads as two words, and a hyphen inside a token name is ambiguous at a line end.
- **Weight:** must
- **Cost:** none (one line may reflow on pp. 10 and 69)

### D3. Fill the blank page 126 with a closing plate
- **Page(s):** 126 (and 93)
- **Now:** p. 126 is entirely blank off-white, between the last plate (p. 125, 222-2022) and the back endpaper (p. 127). It is the only dead page in the book, and on screen it is one empty click.
- **Proposed:** Place one full-page plate on p. 126, caption only. My suggestion is **awalkaday 47-2022** (Waremme, 16 February 2022), the low sun over a field now in the column on p. 93. It closes the book on the sun that opens it in the epigraph on p. 3. The column on p. 93 then keeps 40-2022 alone. The artist may prefer another photograph not yet shown full page.
- **Why:** In a book where all 263 photographs compete for room, a blank page is the cheapest space there is. A last image facing the walker endpaper also ends the book on a photograph rather than on nothing.
- **Weight:** should
- **Cost:** none (the page already exists)

### D4. Reading Guide: right order, all page numbers, the walks listed
- **Page(s):** 20–21
- **Now:** "READING GUIDE → FRONT-2 · 20" comes before "Introduction to the Photo Series → 19". The sub-entries of Artist Statement, Imprint and Appendix have no page numbers, while the others do. The four walks appear in the PDF outline but not in the guide.
- **Proposed:**
  - Swap the two lines so that Introduction (19) comes before Reading Guide (20).
  - Add page numbers to every sub-entry: First Steps 7, Technical Start-up 9, Memory Work 11, Writing Oneself 11; Public Licensing 100, Copyrights 100, Online Shop 101, Acknowledgments 102; The Cover Photo's Secret 108, Four Ethereal Domains 109, Unbanked Ether Underfoot 110.
  - Add the walks as mono lines at their place in the list:
    - "Walk · Six days in Namur → 14"
    - "Walk · Bastogne → 42"
    - "Walk · Nights in Namur → 72"
    - "Walk · Brussels → 96"
- **Why:** A contents list that runs backwards and lists only part of the book weakens trust in the rest. The walks are the book's photographic chapters and deserve a line.
- **Weight:** must (order); should (the rest)
- **Cost:** none (p. 21 has room below "POSTSCRIPT")

### D5. Mend the pages that floats emptied
- **Page(s):** 32–33, 51–52, 80–81, 79
- **Now:** When a column photograph cannot fit, it takes the following text with it:
  - p. 81 holds three lines ("That seed has since blossomed…") under a page that is otherwise empty;
  - p. 51 ends after a third of a page, because the Superhack badge (p. 52) pulled "As an artist, coder and hacker…" over;
  - p. 32 stops at 40 % of the page and p. 33 at 50 %, because 344-2017 pulled "Using rudimentary photographic equipment…" over.
- **Proposed:**
  - p. 80: anchor 356-2017 and the GitHub screenshot *after* "That seed has since blossomed…", so that the paragraph closes p. 80 (there is room down to the folio). On p. 81, set the two as a `photo-row` at mid-height, as on p. 47.
  - p. 51: move the Superhack badge into p. 51's column with the other two badges (three stacked, 40 mm each), so that "As an artist, coder and hacker…" rises to p. 51.
  - p. 33: anchor 344-2017 at the heading "A Belgian Questions, An African Answers", so that "Using rudimentary…" stays on p. 32.
- **Why:** These are the clearest marks of an unfinished draft. A three-line page is the first thing a reader of photobooks notices.
- **Weight:** should
- **Cost:** none (no page is added or removed; compare the contact sheets afterwards)

### D6. Pair the two Namur nights; let daylight open Artist Profiling
- **Page(s):** 83, 86
- **Now:** 82|83 sets 7.6-2018 (Namur street at night) beside 157-2021 (wet cobbled alley in daylight), which do not rhyme. Then 84 and 85 are nights, and 86 is 8-2018 (Namur, night) facing the grey Artist Profiling.
- **Proposed:** Swap p. 83 and p. 86:
  - 82|83 becomes 7.6-2018 | 8-2018, two Namur nights taken one day apart (7 and 8 January 2018);
  - 86 becomes 157-2021, the alley walking toward its arch, facing "Artist Profiling".
  - 7.6-2018 stays on p. 82, as the artist chose.
- **Why:** The interlude 82–86 then reads night, night | night, night | day: two true pairs and a way out into the portrait chapter.
- **Weight:** should
- **Cost:** none

### D7. One "pause" cell in the visual index for 2019–2020
- **Page(s):** 117 (the reflow ends on 124)
- **Now:** In the index, 12-2018 (12 Jan 2018) is followed directly by 153-2021 (2 Jun 2021). Nothing marks the three years without photographs, which the back cover and Catalogue show as "—".
- **Proposed:** Insert one empty cell, the size of a thumbnail frame, between 12-2018 and 153-2021. It holds only the mono label "2019 · 2020" and "—" below it (final wording with the artist). The grid has 264 cells and 263 photographs (p. 124 ends with 29 of 30), so the cell fits exactly.
- **Why:** It is the only place in the book where the silence can be *seen*, in the series' own order. It costs one cell that is empty today.
- **Weight:** should
- **Cost:** none (every later thumbnail shifts by one cell; the index still ends on p. 124)

### D8. Paragraph indents: one rule
- **Page(s):** 7, 11, 38, 41, 58, 59, 65, 67, 69, 90
- **Now:** Paragraphs that follow a column photograph lose their indent: "The project's lines…" (p. 7), "For an accurate…" (p. 11), "In early 2021…" (p. 38), "It's worth pointing out…" (p. 41), "News and viewpoints…" (p. 65), "After landing…" (p. 69), "Beginning in 2013…" and "On the holiday…" (p. 90). Meanwhile the first paragraph after a dateline is indented: "Instagram: the first wall…" (p. 58), "GitHub: a second notebook…" (p. 59), "X: short messages…" (p. 65), "For the final leg…" (p. 67). p. 59 also has no space between paragraphs, while p. 58 does.
- **Proposed:**
  - No indent after a heading, a dateline ("Since …"), a link card, a code block or a note.
  - Indent every other paragraph, also when a float anchor sits between two paragraphs. In CSS, select the paragraph by what precedes it in text, not by `p + p`.
  - Give p. 59 the same paragraph spacing as p. 58.
- **Why:** Irregular indents read as errors in the text itself. Readers cannot tell an indent from a float glitch.
- **Weight:** should
- **Cost:** none (p. 59 may grow by a few lines; it has room)

### D9. Hyphenation off where it hurts, limited where it stays
- **Page(s):** 5, 6, 128, and all notes
- **Now:**
  - The back-cover blurb breaks "foot-" / "prints" and "proce-" / "dure" in a four-line display paragraph.
  - The synopsis (p. 6) hyphenates centred lines: "cre-" / "ative", "plat-" / "forms", "culmi-" / "nation".
  - p. 5 stacks hyphens on consecutive lines: "commit-", "in-", "evi-".
  - The column notes hyphenate in 46 mm: "to-" / "ward", "terri-" / "tory" (p. 50), "al-" / "ready" (p. 33).
- **Proposed:**
  - `hyphens: none` on the back cover, headings, the synopsis, captions, the column notes and the link cards.
  - In the running text, keep hyphenation with `hyphenate-limit-chars: 7 3 3`.
- **Why:** Display text and narrow ragged notes read better unbroken. The limit removes the hyphen ladders without loosening the measure.
- **Weight:** should
- **Cost:** none (the notes may gain a line; the column has room)

### D10. Headings that break on one word
- **Page(s):** 19, 23
- **Now:** "Introduction to the Photo" / "Series" (p. 19). "Beyond Pixels: A Stroll Into" / "Nature" (p. 23).
- **Proposed:** `text-wrap: balance` on h1/h2, or manual breaks: "Introduction to" / "the Photo Series"; "Beyond Pixels:" / "A Stroll Into Nature".
- **Why:** A one-word second line is the most visible flaw on an opening page.
- **Weight:** should
- **Cost:** none

### D11. Synopsis set like the book, not like a web card
- **Page(s):** 6
- **Now:** The two synopsis paragraphs are centred across about 170 mm, with bold lead-ins and hyphenation. It is the only centred prose in the book.
- **Proposed:** Set the two paragraphs at the 125 mm measure, ragged right, against the spine like the running text, without hyphenation. Keep the centred colophon block below the ◈ as it is.
- **Why:** Centred prose over 100 characters per line is hard to read. It is also the first page of continuous text a reader meets after the opening.
- **Weight:** should
- **Cost:** none

### D12. Walk pages inside the page margins
- **Page(s):** 14–15, 42–43, 72–73, 96–97
- **Now:** The walk heading ("Six days in Namur 15–20 June 2021") sits about 4 mm from the top edge. The bottom captions ("168–2021") sit about 4.5 mm from the foot, closer to the edge than any other element in the book.
- **Proposed:**
  - Set the walk heading on the running-head line, in the running-head position.
  - Scale the 2×2 grid down to about 80 mm frames, so that the bottom captions sit no lower than the folio line of text pages.
  - The photographs get smaller, not cropped, with their white margins whole.
- **Why:** On screen the heading looks like a browser header. In print it would fall inside the trim zone.
- **Weight:** should
- **Cost:** none

### D13. One white: drop the panel behind column photographs
- **Page(s):** all text pages with column photographs (e.g. 7, 11, 30, 36, 39, 41, 47, 61, 67, 69, 78–81, 93, 94), and all plate pages
- **Now:** Text pages are off-white (#FBFBF9), and plate and walk pages are pure white (#FFFFFF), so most spreads have two whites. Column and pair photographs sit on a pure-white panel 46 mm wide, which shows as a faint box on the off-white page (very clear on p. 47). The photograph's own white margin then merges with the panel, and only the drop shadow separates them.
- **Proposed:**
  - Remove the panel background on white and off-white pages: the photograph, with its own white margin and shadow, sits directly on the page.
  - Give plate and walk pages the same off-white as text pages.
  - Keep the white panel only on grey pages (cover, back cover, Imprint), where it reads as a mount.
- **Why:** The white margin is part of each photograph. On a slightly warmer page it reads as the print's own border, and every spread becomes one tone.
- **Weight:** should
- **Cost:** none

### D14. Imprint: stop the double photograph and the escaping line
- **Page(s):** 102 (and 128)
- **Now:** awalkaday 91-2022, with the Venice caption, appears twice: on p. 102 and on the back cover. On p. 102 the centred acknowledgments wrap around it, and the last line ("Salim, Suleiman Z., Université de Namur, Valérie H. and Willeke V.") breaks out of the wrap and runs under the caption.
- **Proposed:** Remove 91-2022 from p. 102; it stays on the back cover with its caption. Set the acknowledgments centred across the full text area of p. 102.
- **Why:** It removes the only repeated plate-size photograph and mends the most visible typesetting fault in the back matter.
- **Weight:** should
- **Cost:** none (p. 102 may end higher)

### D15. Appendix and Imprint prose at the book's measure
- **Page(s):** 101 (Online Shop), 108, 109, 110
- **Now:** Running prose spans about 170 mm (p. 109: "The two artworks share roots in a 19th-century park…", about 100 characters per line).
- **Proposed:** Set these paragraphs at 125 mm against the spine. Images, tables and the ENS cards keep the full width. The licence block on p. 101 can stay full width as small print.
- **Why:** These are the only long lines of 10.5 pt text in the book. Their designed pages can keep the full width for pictures without long lines of reading.
- **Weight:** should
- **Cost:** none (each of pp. 108–110 has a third of a page free)

### D16. Imprint logos on one grid
- **Page(s):** 103–105
- **Now:**
  - The logos and labels zig-zag: left, right, centred.
  - Logo heights vary from about 10 mm to 30 mm (the royal arms).
  - The labels are sometimes right-aligned ("Inspired by photo & art books ('22-'24)") and sometimes left-aligned.
- **Proposed:** One two-column grid on each page. Every entry is a heading, a logo at a common height of 12 mm (the arms at the same height), and a mono label under it, all left-aligned to their column.
- **Why:** The credits then read as a list a reader can scan rather than a collage. The tone of the entries (wry, sometimes pointed) shows better in a calm grid.
- **Weight:** could
- **Cost:** none

### D17. Notes, cards and code aligned to what they belong to
- **Page(s):** 4, 34, 46, 59, 61, 67, 88, 90–91, 95
- **Now:**
  - The grey note under a full-page photograph is about 3.5 mm wider on each side than the photograph (p. 4: note 128–783 px, photograph 143–767 px).
  - Link cards have space above them but almost none below; the following text touches the card (pp. 46, 59).
  - The code boxes on pp. 90–91 are inset from the measure, while all others sit flush with it.
- **Proposed:**
  - Make each note box exactly as wide as the photograph's white margin above it.
  - Give link cards equal space above and below.
  - Set the p. 90–91 code boxes flush to the 125 mm measure.
- **Why:** Small misalignments repeated across the book make it look approximate. Aligned, the note visibly "travels with" its photograph.
- **Weight:** could
- **Cost:** none

### D18. Back cover: let the year rules show the counts
- **Page(s):** 128
- **Now:** Under "Photographs by year", the six rules all have the same length: 2017 (30), 2018 (13), 2019 (—), 2020 (—), 2021 (107), 2022 (113).
- **Proposed:** Make each rule's length proportional to its count (113 = full column width, 30 ≈ 27 %, 13 ≈ 12 %). 2019 and 2020 get no rule, only "—".
- **Why:** The small chart would then say what the book says: a start, a long gap, a return. Today it is decoration.
- **Weight:** could
- **Cost:** none

### D19. A weak pair: 24|25
- **Page(s):** 24–25, 36
- **Now:** 168-2022 (a mother and child walking, Antwerp) faces 186-2022 (a boat at a quay, Antwerp). They share a city but nothing visual.
- **Proposed:** Swap 186-2022 with 359-2021, now in the column on p. 36 (a lone figure on a footbridge, Namur). Then 24|25 becomes two images of people walking, at the opening of "Beyond Pixels: A Stroll Into Nature". The boat goes to p. 36, beside "frequent and abrupt moves". Read the p. 36 sentence first; the artist decides.
- **Why:** The spread right after the invitation to walk would show walking.
- **Weight:** could
- **Cost:** none

### D20. Name the first and the last
- **Page(s):** 114–115
- **Now:** 315-2017 and 256-2022 face each other with plain captions. Nothing tells the reader that they are the first and the last of the 263.
- **Proposed (wording to agree with the artist):**
  - p. 114: "awalkaday 315-2017   Namur, 11 November 2017 · the first of 263"
  - p. 115: "awalkaday 256-2022   Namur, 13 September 2022 · the last of 263"
- **Why:** The best spread in the back of the book goes unnoticed without four words.
- **Weight:** could
- **Cost:** none

### D21. Phone readers: point them to the web edition
- **Page(s):** the web page `/pdf/` (not the PDF)
- **Now:** On a phone 360 px wide, the 210 mm page scales the 10.5 pt body to about 8–9 CSS px, the column notes to about 7 px, and the index labels to about 5 px. On a tablet in portrait (about 18 px body) and on a desktop spread (about 16 px body) the PDF reads well.
- **Proposed:** On `/pdf/`, add one line above the viewer, shown only below 600 px width: "On a phone, the web edition reads better: printlab.awalkaday.art". Leave the PDF unchanged.
- **Why:** The 10.5 pt floor protects the page; it cannot protect a phone. The web edition already exists for that screen.
- **Weight:** could
- **Cost:** none (no PDF page)

### D22. The cover's erased words look like a rendering fault
- **Page(s):** 1
- **Now:** The top half of "n'" and "pas" in "Ceci n' est pas un Livre…" is cut away. At full size the effect can be read as intended. At thumbnail size (shop, social previews, the contact sheet) it looks like a font that failed to load.
- **Proposed:** Keep the idea, but make the erasure unmistakable. Either draw one 0.75 pt black rule through "n'" and "pas", with the letters whole, or set the two words whole in the cover grey's darker tone (about 45 % black).
- **Why:** The pun should survive at 200 px wide, where most people first see the book.
- **Weight:** could
- **Cost:** none

## 4. Score

**7 / 10** for photographs and page. The structure, pacing and pairs are those of a considered photobook. What holds it back is mechanical: two spellings of the name, emptied pages and a blank page, irregular indents and hyphenation. D1–D9 would bring it to 8.5 without touching the 128 pages.
