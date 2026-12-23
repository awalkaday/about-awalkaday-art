# Walking Memories v0.8.1 — copy edit and fact-check (third round)

Reviewer: copy editor and fact-checker. I read all of `book-by-page.txt` and checked every reported error on the page pictures (or a zoomed crop of `book.pdf`). Code chips set inside running text (e.g. `daqhris` , `awalkaday.art` .) show a gap before the comma or full stop. That gap is the chip's padding, not a typed space, so it is not reported as an error. Code blocks quoted "exactly as written" (FAQ HTML p. 8–9, tweet p. 66, README p. 90–91, PGP message p. 111–112) are not corrected, because changing them would falsify the record (and would break the PGP signature).

## 1. Fresh look

- v0.8.1 reads as a clean, coherent book. The page references are exact: every page number in the Reading Guide matches its page.
- The running heads follow the stated rule throughout.
- I checked all 263 entries of the Postscript by script. Every name's day number matches its date, and every token ID 1–263 appears once.
- The Catalogue counts by place, year and season match the Postscript exactly (seasons taken as meteorological).
- What remains is a layer of house-style inconsistency:
  - two spellings (American body text, British photo notes and Imprint);
  - two separators in photo names (hyphen in text, en dash in captions);
  - hyphens where ranges need en dashes;
  - a few straight quotes;
  - two date formats;
  - three ways of writing Git.
- There are also a handful of real grammar slips, one wrong order in the Contents, a chapter count that matches nothing on the page, and a few facts worth a second look.

## 2. Keep

- **Captions are exact.** Every full-page caption I checked (about 45) agrees with the Postscript on place and date, and every name agrees with its date as a day of the year.
- **Contents page numbers are all correct** (pp. 5–116). The running heads are right on every text page: the part on the left, the chapter on the right.
- **The Catalogue is right:** 263 by place, by year (30 / 13 / — / — / 107 / 113) and by season (28 / 92 / 39 / 104). The back cover repeats the year counts correctly.
- **The verbatim documents stay verbatim.** The 2017 FAQ, the tweet, the README and the signed PGP message keep their original spelling. This is correct and should stay so.
- **The Venice caption is accurate.** Solidarity Burundi Pavilion within *Domus Diasporica*, Bosnia and Herzegovina Pavilion, Palazzo Malipiero, 9 May – 22 Nov 2026 all match La Biennale's own page (checked: labiennale.org/en/art/2026/bosnia-and-herzegovina; myartguides.com lists 09 May – 22 Nov 2026).
- **The FOSDEM 2023 talk is correct.** "Open Source Software at NASA" matches the FOSDEM archive: Steve Crawford, Janson, keynote, 5 February 2023 (checked: archive.fosdem.org/2023/schedule/event/nasa/).
- **The randomisation commit (p. 61) is dated 3 February 2023** (checked with the GitHub API), as the text says.

## 3. Proposals

Grouped by importance, then by page. "Now" quotes the page exactly.

---

### C1 — Contents order does not follow the pages
- **Page(s):** 20
- **Now:** "READING GUIDE → FRONT-2 · 20" is listed *before* "Introduction to the Photo Series → 19".
- **Proposed:** Swap the two lines, so the list reads: "ARTIST STATEMENT → FRONT-1 · 7 … Writing Oneself, Third Person" / "Introduction to the Photo Series → 19" / "READING GUIDE → FRONT-2 · 20" / "Beyond Pixels: A Stroll Into Nature → 23".
- **Why:** This is the only place where the Contents runs backwards (19 after 20). The book was reordered on purpose (the Reading Guide follows the Introduction), and the list should show that.
- **Weight:** must
- **Cost:** none

### C2 — Chapter count matches nothing on the page
- **Page(s):** 20 (and 6)
- **Now:** p. 20 "A list of 17 chapters and 16 subchapters showing on which numbered page each one appears"; p. 6 "33 Chapters — ENGLISH — Black & White Digital Photography".
- **Proposed:** The list as printed has **18** top-level entries (Walking Memories … POSTSCRIPT) and **27** sub-entries. Either:
  - (a) p. 20: "A list of 18 chapters and 27 subchapters showing on which numbered page each one appears", and p. 6: "45 Chapters — ENGLISH — …"; or
  - (b) keep the numbers and say what they count (for example the web chapters), e.g. "A list of the book's 33 chapters and sections, showing on which numbered page each one appears".
- **Why:** A reader who counts the list gets 18 + 27, not 17 + 16. This is the one claim on the Reading Guide that can be checked against the page itself and fails.
- **Weight:** should
- **Cost:** none

### C3 — Photo names: hyphen in the text, en dash in the captions
- **Page(s):** book-wide. En dash in the full-page captions (e.g. p. 4 "awalkaday 71–2022"), the walk spreads (pp. 14–15, 42–43, 72–73, 96–97), the Postscript (pp. 116–124) and the back cover ("awalkaday 91–2022"). Hyphen in the running text, the column captions and the notes (p. 5 "awalkaday 71-2022", p. 33 "awalkaday 344-2017 →", p. 102 "awalkaday 91-2022").
- **Now:** "awalkaday 71–2022" (p. 4) next to "awalkaday 71-2022" (p. 5).
- **Proposed:** Use the hyphen everywhere: "awalkaday 71-2022", "166-2021", "345-2021", "91-2022", etc. In the build, remove `| replace: "-", "–"` from `_includes/plate.html`, `_includes/walk.html` and `_includes/visual-index.html`, and from the caption of the p. 16 page and the back cover if they are made elsewhere.
- **Why:** The book itself defines the name on p. 69: "linked by a hyphen to the year". The registered token names (`_data/tokens.csv`) also use a hyphen. A name is an identifier, not a range. The same photograph now appears under two spellings on facing pages (pp. 4/5 and 102/128).
- **Weight:** should
- **Cost:** none

### C4 — Two date formats
- **Page(s):** 65, 90
- **Now:**
  - p. 65 "relaying his inhumane misfortune on February 2, 2023."
  - p. 90 "The commits of February 22, 2016 were effective…"
- **Proposed:**
  - p. 65 "…on 2 February 2023."
  - p. 90 "The commits of 22 February 2016 were effective…"
- **Why:** Everywhere else the book writes the day first ("Brussels, 12 March 2022", "15–20 June 2021", "edition of 18 January 2023").
- **Weight:** should
- **Cost:** none

### C5 — One spelling throughout (the body text is American)
- **Page(s):** 11, 33, 39, 41, 95, 101
- **Now / Proposed:**
  - p. 33 note: "Tyre tracks leave the frame" → "Tire tracks leave the frame"
  - p. 39: "Snapseed (uncolouring into greyscale)" → "Snapseed (uncoloring into grayscale)"
  - p. 41 note: "from the city centre back to the camp" → "from the city center back to the camp"
  - p. 95 note: "A square lit as if for judgement day." → "A square lit as if for judgment day."
  - p. 95 note: "A favourite stop on the walking trails of Bastogne" → "A favorite stop on the walking trails of Bastogne"
  - p. 101: "with appropriate credit to the author and a copy of the licence." → "…a copy of the license."; and "under the same licence, with a copy of it" → "under the same license, with a copy of it" (spelling only; the sentences stay as settled)
  - p. 11: "a British artist and theatre-maker" may stay: it is the term the profession uses, even in US English. Change it to "theater-maker" only if you want strict consistency.
- **Why:** The running text is consistently American: "colored", "uncolored", "honoring", "odors", "center", "favor", "traveled", "labeled", "amphitheater", "artifacts", "endeavor", "Acknowledgments". The photo notes and the Imprint licence lines slip into British. On p. 100–101, "Source Code License" and "the licence" now sit a few lines apart.
- **Weight:** should
- **Cost:** none

### C6 — Git written three ways
- **Page(s):** 21, 75, 76, 80, 81, 90 (and running heads 81)
- **Now:** "Public GIT Commits", "GIT Usage History" (Contents p. 21; chapter list p. 75; headings p. 76 and 80; running head p. 81 "GIT USAGE HISTORY"); p. 75 "trails of GIT commits"; p. 80 "a central hub of GIT repositories"; p. 90 "release GIT commits". Beside them: "git commits" (pp. 76, 80), "Git Commit:" (p. 61), "as Git user" (p. 81).
- **Proposed:** "GIT" → "Git" in all eight places: "Public Git Commits", "Git Usage History", "trails of Git commits", "a central hub of Git repositories", "release Git commits". Keep the lowercase "git" in running text if that is your chosen voice (the p. 76 opening "git keeps the history…" is settled).
- **Why:** Git is not an acronym, and its own documentation writes it "Git". All capitals reads as a fourth spelling.
- **Weight:** should
- **Cost:** none

### C7 — "linux"
- **Page(s):** 40, 41
- **Now:**
  - p. 40 "under Ubuntu-flavored linux software."
  - p. 41 "pieces of computer software, linux & git , brought to life by a Finnish-born American inventor"
- **Proposed:**
  - p. 40 "under Ubuntu-flavored Linux software."
  - p. 41 "pieces of computer software, Linux and Git, brought to life by a Finnish-born American inventor"
- **Why:** Linux is a proper name. On p. 41 the two names are a list in a sentence, not code, so the code chip and the "&" can go. (The description of Torvalds is correct: Finnish-born, US citizen since 2010, works at a treadmill desk.)
- **Weight:** should
- **Cost:** none

### C8 — de Gaulle did not write his war memoirs in the third person
- **Page(s):** 13
- **Now:** "Julius Caesar wrote “Commentarii” about his military campaigns in third person (self-documentation and self-mythologizing). Centuries later, Charles de Gaulle followed suit with “Mémoires de guerre”."
- **Proposed:** This goes to the artist as a question, since only the fact is mine to raise. *Mémoires de guerre* is written in the first person; its famous opening is "Toute ma vie, je me suis fait une certaine idée de la France". De Gaulle speaks of himself in the third person in speeches, and now and then of "de Gaulle" inside the memoirs. If the line stays, one accurate form is: "Centuries later, Charles de Gaulle, in “Mémoires de guerre”, would at times name himself in the third person."
- **Why:** The sentence offers him as a precedent for third-person self-writing, and the claim as worded is not accurate. Checked by web search on the memoirs' opening; Cambridge Core lists the study "De Gaulle's Memoirs: The Hero as History", on his self-presentation.
- **Weight:** should
- **Cost:** none

### C9 — Missing article
- **Page(s):** 13
- **Now:** "Henry Adams wrote “The Education of Henry Adams” in third person to examine himself as case study, objectified for analysis."
- **Proposed:** "Henry Adams wrote “The Education of Henry Adams” in third person to examine himself as a case study, objectified for analysis."
- **Why:** Grammar.
- **Weight:** should
- **Cost:** none

### C10 — Straight quotes among curly ones
- **Page(s):** 6, 12, 101 (and 59)
- **Now:**
  - p. 6 "This artist's book documents…" and "It's the online culmination"
  - p. 12 "precedents of this artist's book"
  - p. 101 "The 'right of the soil' (in Latin, jus soli)"
  - p. 59 link card "Source Code for the Gallery's Beta Testing" (monospace)
- **Proposed:**
  - p. 6 "This artist’s book documents…" / "It’s the online culmination"
  - p. 12 "precedents of this artist’s book"
  - p. 101 "The ‘right of the soil’ (in Latin, *jus soli*)"
  - p. 59 "Gallery’s" (optional, since it is in the code face)
- **Why:** Every other apostrophe and single quote in the book is curly. These lines are raw HTML in the source, so the typographer did not convert them.
- **Weight:** should
- **Cost:** none

### C11 — Closed em dashes among spaced ones
- **Page(s):** 33, 128
- **Now:**
  - p. 33 "gave an incorrect location—his father was in Rwanda" and "(‘spinning top’)—untethered, directionless"
  - p. 128 back cover "an exiled wanderer’s eight-year odyssey—263 photographs, a blockchain archive, and an asylum procedure—told in parallel"
- **Proposed:**
  - p. 33 "gave an incorrect location — his father was in Rwanda" and "(‘spinning top’) — untethered, directionless"
  - p. 128 "an exiled wanderer’s eight-year odyssey — 263 photographs, a blockchain archive, and an asylum procedure — told in parallel"
- **Why:** The rest of the book spaces its dashes (p. 5 "at once — and survival", p. 30 "— ‘The Engineers’ in Arabic —"). Only the spacing changes; the back-cover wording stays as settled.
- **Weight:** should
- **Cost:** none

### C12 — Hyphens where ranges and pairs need an en dash
- **Page(s):** 10, 11, 30, 33, 66, 93, 103–105
- **Now / Proposed:**
  - p. 10 "the timeframes of Aug-Oct 2016 and Dec 2020-Feb 2021." → "the timeframes of Aug–Oct 2016 and Dec 2020–Feb 2021."
  - p. 11 "for nearly a year and a half (2023-2025)." → "(2023–2025)."
  - p. 30 heading "Beijing-Bujumbura Nightmares" → "Beijing–Bujumbura Nightmares"
  - p. 33 "the first course of Belgian legal asylum procedures (2016-2018)" → "(2016–2018)"
  - p. 66 "edition of 18 January 2023, pages 10-11." → "pages 10–11."
  - p. 93 "near the Belgian-Luxembourg border" → "near the Belgian–Luxembourg border"
  - p. 103 "('16, '18, '20-'21)" → "('16, '18, '20–'21)"
  - p. 104 "('22-'24)" → "('22–'24)"; "('23-'24)" → "('23–'24)"
  - p. 105 "('25-'26)" → "('25–'26)"
- **Why:** The book already uses the en dash for ranges elsewhere ("15–20 June 2021", "2017–2024", "21 March – 9 April 2022"). These are the remaining hyphens.
- **Weight:** should
- **Cost:** none

### C13 — Spaced hyphens in the Acknowledgments
- **Page(s):** 102
- **Now:** "Back to Camp - Les Scouts Fédération" and "Doc’Riders - Médecins du Monde" (the second falls at a line end, leaving "Doc’Riders -" alone).
- **Proposed:** "Back to Camp – Les Scouts Fédération" and "Doc’Riders – Médecins du Monde", with a no-break space before each dash (`Doc’Riders&nbsp;– Médecins du Monde`).
- **Why:** A spaced hyphen is a typewriter dash. The no-break space stops the dash from hanging at the end of a line.
- **Weight:** should
- **Cost:** none

### C14 — Season names in capitals
- **Page(s):** 30, 90
- **Now:**
  - p. 30 "a one-week cocktail of arbitrary ingredients in Spring 2016."
  - p. 90 "his sunrise portrait on top of the sacred Mount Tai (Spring 2016)"
- **Proposed:**
  - p. 30 "…in spring 2016."
  - p. 90 "(spring 2016)"
- **Why:** The same page 30 has "at the end of spring 2016" two lines earlier. Elsewhere the book writes "summer 2017", "the spring of 2022".
- **Weight:** should
- **Cost:** none

### C15 — "Church bell"
- **Page(s):** 94
- **Now:** "as if it were imitating a Church bell,"
- **Proposed:** "as if it were imitating a church bell,"
- **Why:** This is a common noun (compare "the Catholic God" just above, where the capital is right).
- **Weight:** should
- **Cost:** none

### C16 — Two slips in the Instagram link cards
- **Page(s):** 46
- **Now:**
  - "Its original version was lost; but a copy was recovered, named and minted in the first quarter of 2023."
  - "The last photo in this series, posted on Instagram in Sept 2022, which was later preserved on the blockchain."
- **Proposed:**
  - "Its original version was lost, but a copy was recovered, named and minted in the first quarter of 2023."
  - "The last photo in this series, posted on Instagram in Sept 2022 and later preserved on the blockchain."
- **Why:** A semicolon cannot come before "but". The second sentence has no main verb, and the "which" clause hangs; the fix keeps it as a caption-style fragment, like its neighbours ("The 1st photo on Instagram.").
- **Weight:** should
- **Cost:** none

### C17 — Missing article
- **Page(s):** 38
- **Now:** "a smartphone, operating under Android One software system, was purchased"
- **Proposed:** "a smartphone, operating under the Android One software system, was purchased"
- **Why:** Grammar.
- **Weight:** should
- **Cost:** none

### C18 — Missing article
- **Page(s):** 52
- **Now:** "due to lodging reasons linked to concurrent Olympic Games."
- **Proposed:** "due to lodging reasons linked to the concurrent Olympic Games."
- **Why:** Grammar. (Fact checked: EthCC[7] and ETHGlobal Brussels did move to Brussels in July 2024 because of the Paris Olympics.)
- **Weight:** should
- **Cost:** none

### C19 — "constructed since"
- **Page(s):** 62
- **Now:** "A 3D exhibition hall, constructed since the springtime of 2023, welcomes all digital visitors"
- **Proposed:** "A 3D exhibition hall, under construction since the springtime of 2023, welcomes all digital visitors". If it is finished: "A 3D exhibition hall, built from the springtime of 2023 onwards, welcomes all digital visitors".
- **Why:** "Constructed" (a completed act) does not combine with "since" (ongoing). See also Q9 on the dates.
- **Weight:** should
- **Cost:** none

### C20 — Abbreviated months and a numeral in the link cards
- **Page(s):** 46, 47
- **Now:**
  - p. 46 "posted on Instagram on his birthday in Nov 2017."
  - p. 46 "posted on Instagram in Sept 2022"
  - p. 47 "The final photo of Oct 2022 on Instagram. Its original file plus 4 others of that October"
- **Proposed:**
  - p. 46 "…in November 2017."
  - p. 46 "…in September 2022"
  - p. 47 "The final photo of October 2022 on Instagram. Its original file plus four others of that October"
- **Why:** The surrounding text spells months out ("in November 2017 and September 2022"). Small numbers are spelled out elsewhere ("two seasons", "four ways"). "Sept" also differs from the Postscript's "Sep".
- **Weight:** could
- **Cost:** none

### C21 — "catalog" against "Catalogue"
- **Page(s):** 61
- **Now:** "which ultimately hosts a catalog of 263 photographs"
- **Proposed:** "which ultimately hosts a catalogue of 263 photographs"
- **Why:** The book's own section is "CATALOGUE" (pp. 21, 106–107), so the reader sees both forms. "Catalogue" is also standard in American art-book usage, so this does not clash with C5.
- **Weight:** could
- **Cost:** none

### C22 — Licence name written two ways
- **Page(s):** 100, 101, 128
- **Now:** p. 100 "Source Code License: EUPL 1.2"; p. 128 "Source code EUPL 1.2"; p. 101 "Source code (EUPL-1.2):"
- **Proposed:** p. 101 "Source code (EUPL 1.2):"
- **Why:** This is the same licence; two of the three places already write "EUPL 1.2". Only the label changes, not the settled sentence.
- **Weight:** could
- **Cost:** none

### C23 — EthCC styling
- **Page(s):** 109
- **Now:** "EthCC [7] & ETHGlobal Brussels in the summer of 2024."
- **Proposed:** "EthCC[7] & ETHGlobal Brussels in the summer of 2024."
- **Why:** The organisers write the edition number in brackets with no space ("EthCC[7]").
- **Weight:** could
- **Cost:** none

### C24 — Rivers and sculpture title
- **Page(s):** 108
- **Now:** "Sculpted in bronze by Belgian artist Nat Neujean, The Daughters of Water (1951) depicts two intertwined nymphs, symbolizing two European rivers: Meuse and Sambre."
- **Proposed:** "Sculpted in bronze by Belgian artist Nat Neujean, *The Daughters of Water* (1951) depicts two intertwined nymphs, symbolizing two European rivers: the Meuse and the Sambre."
- **Why:** River names take the article in English. The title of a work is set in italics (the book italicises *Tutsi*, *crime de lèse-majesté*). See Q20 for the original French title.
- **Weight:** could
- **Cost:** none

### C25 — Names and dates broken across lines
- **Page(s):** 10, 69, 102
- **Now:**
  - p. 10 the chip "awalka-/day" is hyphenated at a line end
  - p. 69 "awalkaday 185-/2022" is split at the hyphen across two lines
  - p. 102 the Venice caption breaks "9 May – 22 / Nov 2026"
  - p. 10 a line also begins with a dash ("— an online page")
- **Proposed:**
  - Forbid hyphenation and line breaks inside code chips and photo names (`white-space: nowrap; hyphens: none` on `code`).
  - p. 102: write "9 May – 22&nbsp;Nov&nbsp;2026".
  - p. 10: put a no-break space before the dash ("about.awalkaday.art&nbsp;— an online page").
- **Why:** A name, like a token ID, should be read in one piece.
- **Weight:** could
- **Cost:** none (check the p. 10 and p. 69 line counts after the change)

### C26 — Sub-entries without page numbers in the Contents
- **Page(s):** 20–21
- **Now:** "First Steps", "Technical Start-up", "Memory Work", "Writing Oneself, Third Person", "Public Licensing", "Copyrights", "Online Shop", "Acknowledgments", "The Cover Photo’s Secret", "Four Ethereal Domains", "Unbanked Ether Underfoot" have no page numbers, while all other sub-entries do.
- **Proposed:**
  - "First Steps → 7", "Technical Start-up → 9", "Memory Work → 11", "Writing Oneself, Third Person → 11"
  - "Public Licensing → 100", "Copyrights → 100", "Online Shop → 101", "Acknowledgments → 102"
  - "The Cover Photo’s Secret → 108", "Four Ethereal Domains → 109", "Unbanked Ether Underfoot → 110"
  - (all verified on the pages)
- **Why:** The Reading Guide promises "on which numbered page each one appears".
- **Weight:** could
- **Cost:** none (check that p. 21 still holds the second half)

### C27 — "open source" as an adjective
- **Page(s):** 78
- **Now:** "An open source ethos which embodies principles such as transparency…"
- **Proposed:** "An open-source ethos which embodies principles such as transparency…"
- **Why:** The adjective is hyphenated everywhere else ("open-source project", "open-source code", "open-source computing software"). The heading "Open Source Software" and "25 years of open source" can stay as they are (a name and a noun).
- **Weight:** could
- **Cost:** none

### C28 — Prime number wording
- **Page(s):** 107
- **Now:** "The total of 263 is a prime number that is irreducible by any number other than itself and one."
- **Proposed:** "The total of 263 is a prime number, divisible by no number other than itself and one."
- **Why:** In arithmetic, a prime is *divisible* only by one and itself; "irreducible" belongs to other mathematical objects. The pun with "resists administrative subdivision" in the next sentence still works.
- **Weight:** could
- **Cost:** none

## 4. Questions for the artist

These may be deliberate. I don't propose a fix, only point at them.

1. **p. 4 / p. 5:** The note reads "Two paved roads diverge from a single point somewhere in Belgium", while the caption above says "Brussels, 12 March 2022". Is the vagueness meant (the allegory), or should it be "somewhere in Brussels"?
2. **p. 7:** "the A Walk, A Day art project". The project is otherwise "A WALK≡A DAY" or "awalkaday". Is this third form intended?
3. **p. 7:** "Until it was terminated with an emphasis on narrative writing, …" stands as a sentence on its own (a fragment). Is that deliberate?
4. **p. 9:** "The three-bar symbol ≡ … piqued my interest as an indicator of logical equivalence and the monetary unit of a currency on the Ethereum blockchain." Ether's symbol is Ξ (capital Greek xi), which only *resembles* ≡. If the resemblance is the point, you could write "…and, in its likeness to Ξ, the monetary unit of…".
5. **p. 12:** Only the first of the four headings has the prefix "i-" ("i-Protection"). Is it a pun on "I"? If so, it stands alone among the four.
6. **p. 30:** "On the torturous path…". The usual idiom is "tortuous" (winding). "Torturous" may be intended here; please confirm.
7. **p. 32:** "an idea sparkled in his mind". The usual verb is "sparked". Also, the same page has "his 24th wintertime birthday", while pp. 40, 46 and 49 place the birthday in November (Singles' Day, "his November birthdate"), which is autumn. Is "wintertime" meant figuratively?
8. **Names of the protagonist:** "Chris" (pp. 32, 50, 89, 90), "Chris-Armel" (pp. 11, 89), "daqhris" (passim). Is "Chris" alone a deliberate register for the camp and handyman years?
9. **p. 46 vs p. 62 (dates):** p. 46 says the .ART registry posted a message "citing the virtual exhibition hall" in **February 2024**. p. 62 says the hall caught attention "at launch in the spring of 2024". Was the hall launched in winter, or was the message later?
10. **p. 50:** Bastogne is "associated with a USA-led victorious offensive during the Second World War". The Battle of the Bulge was a German offensive; Bastogne is remembered for the American *defence* (the siege of December 1944) and the relief that followed. Possible wording: "a town associated with a USA-held, victorious stand during the Second World War".
11. **p. 52:** "his next blockchain-based artistic projects began: Zinneke Rescue Mission, to be preceded by Mission Enrollment." The tenses clash ("began" … "to be preceded"). Which project came, or will come, first?
12. **p. 59:** "a Jesuit-affiliated public university". The Université de Namur is a Catholic (Jesuit) university, state-funded but legally a private "université libre". You might write "a Jesuit-affiliated university".
13. **p. 69:** "…on Valentine’s Day in 2023, fortunately one day before a scheduled eviction". Press reports date the *start* of the evacuation of the rue des Palais squat to 14 February 2023 itself (La Libre and L'Avenir, both 14 February 2023: "la Région bruxelloise entame l'évacuation"; "les premiers bus ont quitté les lieux"). It continued on the 15th and 16th. If your departure was on the 15th, the sentence holds; please confirm.
14. **p. 69:** "Each name … begins with the artistic theme awalkaday, then ends with a computer-calculated day of the year, linked by a hyphen to the year". The name actually ends with the year. Possible wording: "then continues with a computer-calculated day of the year, linked by a hyphen to the year…".
15. **p. 76:** "git commits are snapshots…" starts a sentence in lowercase. The chapter opening ("git keeps the history…") is settled; is this second lowercase start also intended?
16. **p. 80:** "Much earlier fragments of his public code contributions were likely archived … in February 2020". This follows a paragraph saying the oldest signed commits date from February 2016. Earlier than what? Perhaps "Fragments of these early contributions were likely archived…".
17. **p. 90:** 学院 (xuéyuàn, "college") and 学员 (xuéyuán, "cadet") differ in tone. Strictly, they are near-homophones, and the second character is not printed. One possible form: "and a near-homophone of 学员 (xuéyuán), meaning ‘officer cadet’…". Please check the pinyin you prefer.
18. **p. 101:** The settled sentence for CC BY-NC-ND does not mention the NonCommercial condition. The preceding paragraph covers commercial use, so the meaning is safe, but a reader of the one sentence alone may miss it. Flagged only; no change proposed.
19. **p. 103 vs p. 10:** The freeCodeCamp caption gives "('16, '18, '20-'21)"; the text on p. 10 names only "Aug-Oct 2016 and Dec 2020-Feb 2021". Is 2018 missing from the text, or extra in the caption?
20. **p. 108:** The sculpture is known in Namur as *Les Filles de l'eau*. RTBF (30 May 2025) reports it back in the parc Louise-Marie after restoration and says it was installed "devant le casino de Namur dans les années 50". You might give the French title once: "*Les Filles de l’eau* (The Daughters of Water, 1951)". The "installed … later" wording is also worth checking against that report.
21. **p. 110:** "Established in July 2021, and signed with a cryptographic algorithm". The signature on pp. 111–112 carries the creation time 6 August 2021, 13:33 UTC (I decoded the signature packet). Founding in July and signing in August are compatible, but a reader who checks will see August.
22. **p. 110 vs p. 50:** "daqhris.eth Cryptoassets Growth Fund" vs "a crypto-assets growth fund". If the former is a proper name, it can stay, but you could align the common noun on p. 50 ("a cryptoassets growth fund").
23. **p. 95:** The two notes give only the place ("awalkaday 12–2018 Namur", "awalkaday 153–2021 Bastogne"). Every other caption gives the date. Is this deliberate for the row?
24. **p. 102:** The Acknowledgments are *nearly* alphabetical. "AJ" comes before "Anna R." and "Agami A."; "Amandine N." before "Alice D."; "Marthe P." before "Maison Médicale"; "Sylvie T. & Patrick F." between O and P; "Public Welfare Workers" and "Ram Patra" after "Samusocial"; "Simon T., Shila A., Salim" out of order. If alphabetical is intended, the order is: Adva Z. & Daan V., Agami A. & Grysbok H., AJ (@ajlkn), Alice D. & Cyril M., Amandine N., Andrée D., Anna R. & Christophe M., Anthony H., Back to Camp – Les Scouts Fédération, Begüm E., Britt H., Cécile G., Christine C., CHU St-Pierre de Bruxelles, Claire L.-M., Croix-Rouge de Belgique, Doc’Riders – Médecins du Monde, Effi W. & Amir B., ETHGlobal, FOSDEM, Hectolitre, Jean de Dieu N., Jovial & Jadès, Karina B., Khadja N., Maison Médicale 1190, Marthe P., Maxime P., Michel D., New Must Computer SPRL, Nicolas G., Obscura Team (Tony, Omar & Wim), Opération Thermos, Ornella V., Peter K., Public Welfare Workers (Caroline R., Nadège N., Tom V., Youssra E.), Ram Patra, Rotary Club Bastogne, Salim, Samusocial Brussels, Scolastique N. & Anselme N., Shila A., Simon T., Suleiman Z., Sylvie T. & Patrick F., Université de Namur, Valérie H. and Willeke V. "Ram Patra" is also the only full surname among initials.
25. **p. 100:** "Typeset and coded with claude". It is set as a code chip like `gitbook-bot`, so a handle is plausible; as a product name it would be "Claude".

## 5. Score

**7.5 / 10 for copy and consistency.** The facts, captions, page references and counts are unusually solid for a draft. What keeps the score down is house style: one spelling, one dash and quote system, one form of photo name, one way of writing Git and dates. Applying C1–C18 would take it to about 9.

---

*Checks made online:*
- labiennale.org and myartguides.com: Bosnia and Herzegovina Pavilion, Palazzo Malipiero, *Domus Diasporica*, 9 May – 22 Nov 2026
- archive.fosdem.org/2023: "Open Source Software at NASA", Steve Crawford, 5 Feb 2023
- GitHub API: commit 3043b3f, 3 Feb 2023, "randomize the display order of artworks"
- RTBF article 11554946: Nat Neujean, "Filles de l'eau", parc Louise-Marie
- La Libre and L'Avenir, 14 Feb 2023: start of the evacuation of the rue des Palais squat, Schaerbeek
- Web search on the first-person opening of de Gaulle's *Mémoires de guerre*

*Checked offline:* the PGP signature date, by decoding the packet on p. 112. I did not verify "MONOLITH Gallery inside Sellen Hall" (p. 46) or "Rightclick" (p. 51): my search found nothing conclusive, so I made no proposal on them.
