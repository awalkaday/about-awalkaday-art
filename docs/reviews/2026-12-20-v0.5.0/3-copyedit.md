# Copy-edit and fact check: Walking Memories, draft v0.5.0

## Verdict
The skeleton of the book is sound: every contents page number, the location and year tables, all 263 day numbers against their dates, and every dated plate caption agree with the Postscript. The prose is not yet final: it has about 60 certain errors, mostly prepositions, hyphens, apostrophes and commas; the worst are a missing sign in quoted code (p. 56), a lost line in the signed message (p. 112), a season table that does not match the dates (p. 107) and a mint date that contradicts itself (pp. 17, 46, 63). One careful pass would fix nearly all of it without touching the voice; facts need the artist's decision in about ten places.

## 1. Certain errors

### Facts, numbers and broken material
| Page | Quote | Correction |
|---|---|---|
| 17 | "Ethereum blockchain since springtime of 2023" | Contradicts p. 46 ("in February 2023") and p. 63 ("Valentine's Day in 2023"). Use "since February 2023" |
| 56 | "Math.floor(Math.random()    100)" | The multiplication sign is missing: `Math.random() * 100`. Already corrected in the repository (pull request 44), but the PDF under review was made before that: re-export |
| 112 | page starts at "iQIzBAEBCAAdFiEEhxUjsxFFwjNUNY2UEcav5WsnH4gF" | The line `-----BEGIN PGP SIGNATURE-----` is lost at the page break. It is in the source file, but printed on neither p. 111 nor p. 112 |
| 107 | Autumn "29", Winter "93", Summer "102" | By the dates on pp. 116–124, and the month rule all other photographs follow, the counts are Autumn 28, Winter 92, Spring 39, Summer 104. Three tokens carry the wrong season: 115 (19 Nov 2017, filed as Winter), 254 and 253 (7 and 8 Aug 2022, filed as Autumn). If the token metadata must stand, add a note instead |
| 72 | "Source Software Developer Conference" | FOSDEM is the Free and Open Source Software Developers' European Meeting (see section 4) |
| 56 | "dedicated to `awalkaday.art`" | Raw Markdown backticks are printed. Remove them |
| 52 | "(https://www.instagram.com/walk.day/)" | The link box has no label, only an address in brackets. Add "instagram.com", as elsewhere |
| 13 | "Online Photo Store" | The heading on p. 101 is "Online Shop". Use one name |
| 13, 108 | "Three extra spatial stories" (p. 108) | The contents list only two. "Unbanked Ether Underfoot" (p. 110) is missing |
| 12, 21 | "A Stroll into Nature" (p. 12) / "A Stroll Into Nature" (p. 21) | Use one capitalisation |
| 5 | "5 year lifespan" | Given as a quotation, but the page "preserved exactly as written" says "lifespan is 5 years" (p. 6). Quote the real words |

### Spelling, grammar, punctuation
| Page | Quote | Correction |
|---|---|---|
| 4 | "project from inception in 2017" | "from its inception" |
| 10 | "power-abusers retribution" | "power-abusers' retribution" |
| 10 | "The artist book's literary, cultural, political precedents" | "The artist's book's literary, cultural and political precedents", or better "The literary, cultural and political precedents of this artist's book" |
| 10 | "followed suit, “Mémoires de guerre”" | "followed suit with" |
| 10 | "bureaucratic third-person that defines" | "third person" (noun, no hyphen) |
| 28 | "two blank years in-between" | "in between" |
| 32 | "to attempt escaping from" | "in an attempt to escape" |
| 34 | "Ubuntu-flavored linux software" | "Linux" |
| 35 | "in exchange of cash" | "in exchange for cash" |
| 35 | "HP Elitebook" | "HP EliteBook" |
| 35 | "a military grade computer" | "military-grade" |
| 35 | "fresh off the boat friends" | "fresh-off-the-boat friends" |
| 41 | "collection evolved since its launch" | "has evolved since its launch" |
| 42 | "posted on Instagram during his birthday" | "on his birthday" |
| 44 | "battled everyday an autoimmune" | "battled every day" |
| 44 | "nearby a tax heaven kingdom" | "near a tax haven". For "kingdom", see section 2 |
| 45 | "four-months salary" | "four-month salary" or "four months' salary" |
| 45 | "who can do-it-all" | "who can do it all" |
| 47 | "printed at the back of the sportswear" | "on the back" |
| 53 | "free attendance to French-spoken lectures" | "free attendance at French-language lectures" |
| 53 | "Jesuits-affiliated" | "Jesuit-affiliated" |
| 53 | "was rewarded, with a two-times university drop-out" | "was rewarded with a two-time university drop-out" (no comma) |
| 53 | "A graph visualizing years-long coding process" | "the years-long coding process" |
| 55 | "fresh-eye perspectives every load time" | "fresh perspectives on every load" |
| 59 | "where the artist posting via @awalkadayart, connects" | "where the artist, posting via @awalkadayart, connects" |
| 59 | "no longer laid down on a soft bed" | "no longer lay down" |
| 61 | "a cryptocurrency wallet, that had been activated" | Remove the comma |
| 61 | "has a file on-display below" | "on display" |
| 63 | "ironically-named" | "ironically named" |
| 63 | "vanished into thin air, transcended the confines" | "vanished into thin air and transcended" |
| 63 | "the year of when the photo" | "the year when the photo" |
| 72 | "was an active contributor" ... "every year since 2020" | "has been an active contributor" |
| 73 | "25 years of open-source" | "open source" (noun) |
| 74 | "split between on-campus or off-campus" | "between on-campus and off-campus" |
| 84 | "a two-letter Mandarin translation" | "two-character" |
| 84 | "bought with his student's savings" | "his student savings" |
| 84 | "institution for higher learning" | "institution of higher learning" |
| 85 | "engineering knowhow" | "know-how" |
| 89 | "not all decisionmakers" | "decision-makers" |
| 90 | "ethnicity associated to" | "associated with" |
| 90 | "bowing to Muslim religion" | "the Muslim religion" |
| 90 | "Egyptair airplane" | "EgyptAir" |
| 92 | "logs publicly footprints around" | "publicly logs footprints" |
| 94 | "Not winking at courts" ... "but to Time itself" | "but at Time itself" |
| 99 | "Due to lack of a sedentary" | "Due to the lack of" |
| 101 | "in latin, jus soli" | "in Latin" |
| 101 | "did not vanish in our collective memory" | "from our collective memory" |
| 108 | "before a sculpture was later installed" | Delete "later" |
| 109 | "19th century park" | "19th-century park" |
| 110 | "the founding of daqhris.eth" | "the founding of the daqhris.eth Cryptoassets Growth Fund" |

### Links that work on screen but point wrongly
This is a screen-first PDF, so the addresses behind the words matter. I compared link targets in the file; I could not open them all.
- **p. 32**, "Air Force One": the target is `.../Air_Force_One_/(disambiguation/)`. The slashes are misplaced; it should be `Air_Force_One_(disambiguation)`.
- **pp. 42 (story link), 61, 74, 75, 108, 109**: these targets contain a stray backslash (`\&`), so whatever follows it may be ignored. The same link on p. 76 is clean and can serve as the model for p. 75.
- **p. 9**, "is available here": a reader of a printed copy gets no address.

## 2. Doubtful cases: questions to the artist

| Page | Quote | Question |
|---|---|---|
| 5 | "Until it was terminated with an emphasis" | A sentence fragment. Join it to the previous sentence? |
| 7 | "the monetary unit of a currency on the Ethereum blockchain" | Ether's sign is Ξ (Greek Xi), not ≡. They look alike. Say "resembles"? |
| 7 / 103 | "Aug-Oct 2016 and Dec 2020-Feb 2021" / "'16, '18, '20-'21" | Was there a 2018 period or not? |
| 9 | "somehow no trace of the family name Iradukunda" | True of the narrative, but the name is on pp. 1 and 100. Add "in the narrative"? |
| 12 | "A list of 15 chapters and 17 subchapters" | 16 chapter-level lines are printed, so 15 holds only without the cover; ten further sub-entries have no page number. The total of 32 does match p. 4. Say "cover not counted"? |
| 4 | "about-awalkaday-art/tree/book" | This PDF is built from the `printlab` branch. Is `book` the address you want here? |
| 28 | "revolves around locations in Belgium" | Two photographs are from Metz, France (pp. 33, 106, 121). Same question for p. 4, "throughout Belgium, Europe". Add "and, twice, in Metz"? |
| 31, 63 | "receiving secure software updates" / "whose secure updates" | Do you mean "security updates"? The link behind p. 63 goes to the Android security bulletin |
| 32 | "obviously unprivileged by their mediocre sensors" | "underprivileged" or "handicapped"? |
| 34 | "The nearly decade-old computing device" | Bought in 2015, so eleven years old in a book dated December 2026 |
| 40 | "somewhere in Belgium" | The caption above says "Brussels". Deliberate? |
| 42 / 56 | "in February 2024" / "at launch in the spring of 2024" | The .ART message cited the exhibition hall in February, before its stated launch. Which is right? |
| 44 | "tax heaven kingdom" | If this is Luxembourg, it is a Grand Duchy. If "heaven" is a pun, it reads as a typo |
| 45 | "a USA-led victorious offensive" | The Battle of the Bulge was a German offensive. "a US-led victorious defence"? |
| 46 | "Firstly, the relocation" / "Secondly, the recovery" | Both are fragments with no main verb. Intended as a list? |
| 52 | "on an almost daily basis, continuously for years" | Contradicts the "gap of two blank years" (p. 28). Drop "continuously"? |
| 53 | "affiliated public university" | Namur is a private, subsidised institution (section 4). Drop "public"? |
| 53 | "their testing phase began" | Whose? The sentence has no plural subject it can refer to |
| 70 | "Each commit captures modifications made by the developer(s), cryptographically signed" | Signing is optional in git. True of yours, not of commits in general |
| 70 | "witnessed by a global network of servers" | Git alone does not do this; it would describe a blockchain. Keep as an image or qualify? |
| 84 | "a homophone of xué yuán" | 学院 is xuéyuàn, "officer cadet" (学员) is xuéyuán: the last tone differs. "Near-homophone"? Printing both with tones would help |
| 89 | "On the torturous path" | "Torturous" (painful) or "tortuous" (winding)? Both fit |
| 89 / 91 | "in the winter of 2016" / "24th wintertime birthday" | The birthday photograph is dated 11 November, which the book's own table counts as Autumn |
| 91 | "for almost ten months" | 11 November 2016 to July 2017 is eight months. Ten gives September 2017. Which moment is meant? |
| 92 | "Until the day his exhausted mind" | The sentence never reaches a main clause. Attach it to the paragraph before? |
| 94 | "The Englishmen's adage" | The known saying is about an apple. "A twist on the English adage"? |
| 94 | "the Greco-Roman God of Time" | Chronos is Greek; the Roman counterpart is Saturn |
| 95 | "as if for judgement day" | Capitals if the biblical day: "Judgement Day" |
| 110 | "Established in July 2021, and signed" | Grammatically it is the "personal story" that was established. "Written"? |
| 116–123 | "326.5–2017    111" / "326.5–2017    112" | Five names are used by two tokens each: 325-2017, 326.5-2017, 340-2021, 15-2022, 151-2022. If these are the on-chain names, one line of explanation would stop readers reporting it |
| 101 | "You must give appropriate credit" | NC-ND licences do not meet the usual definition of "open source"; only the EUPL code does. "Open-source" on pp. 4 and 128 may be challenged |

## 3. Inconsistencies

**English variant.** American spelling dominates: "colored", "favor", "catalog", "theater", "traveled", "labeled", "organized". British forms appear at:
- p. 32 "uncolouring into greyscale"
- p. 35 "city centre"
- p. 92 "Tyre tracks"
- p. 95 "favourite" and "judgement"
- p. 106 "CATALOGUE" (against "catalog" on p. 55)
- p. 9 "theatre-maker" (acceptable as a profession)

Most of these are in the photo notes, which read as written by another hand. American throughout is the smaller job.

**Photo names.** P. 63 says the name is "linked by a hyphen". Captions on full plates, the cover and the Postscript use an en dash ("awalkaday 174–2021", p. 16); captions inside chapters use a hyphen ("awalkaday 174-2022", p. 63). P. 108 and the cover differ for the same photograph. Use the hyphen everywhere: it is the on-chain name.

**Git.** Four forms: "GIT", "Git", "git" in prose and `git` in code type. P. 70 has two of them in heading and first line. It is not an acronym: "Git" for the system, `git` for the command.

**Open source.** "Open Source Software" (p. 72), "open source ethos" (p. 72), "open-source project" (p. 7), "Business Plan for Open-Source" (p. 102). Hyphenate only before a noun.

**Project name.** "A Walk, A Day" (p. 5), "A WALK≡A DAY" (pp. 6, 7, 35), "awalkaday" elsewhere. Historical, but p. 5 is the odd one out: it introduces the HTML page with a form that page does not use.

**Instagram account.** "@all.day.walking" (p. 6, historical) and "@walk.day" (p. 52). Say once that it was renamed, if so.

**Smaller points**
- Fund: "crypto-assets growth fund" (p. 45), "Cryptoassets Growth Fund" (p. 110).
- Licence: "EUPL 1.2" (pp. 100, 128), "EUPL-1.2" (p. 101).
- "artist's book" (pp. 4, 5, 73), "artist book" (p. 10), "artbook" (p. 128).
- "timestamped" (p. 4), "time-stamped" (pp. 9, 76).
- Dates in running text: "February 2, 2023" (p. 59), "February 22, 2016" (p. 85), "8th day of May 2024" (p. 108); captions use "23 June 2021".
- Dashes: spaced in the chapters, closed on p. 128 and in one paragraph of p. 92.
- Apostrophes: straight on p. 4 ("This artist's book", "It's the online") and p. 101 ("'right of the soil'"), curly elsewhere.
- Quotation marks: titles and quotations alternate between ‘single’ and “double” without a rule (both on p. 10). French guillemets on p. 92 lack French inner spaces.
- Running heads: p. 13 says "CONTENTS" and p. 107 "PHOTOGRAPHIC TABLES", while other chapters in capitals repeat the chapter title ("IMPRINT", "APPENDIX").

**Historical documents: leave as is, probably**
- p. 6, HTML page: "millenials"; "Sun is up and running, everyday"; "a white wide frame"; "generations of kids are growing"; spaces before "!" and ":".
- p. 7, HTML page: "traveled to Eastern Asia, Middle East".
- p. 60, post: "Since December 2022, I'm stuck".
- p. 85, README: "It is a made of results"; "Few bits of details about myself".
- p. 111, signed message: "(i.e: food". Any change would break the signature.

## 4. Fact checks

| # | Page | Claim | Result |
|---|---|---|---|
| 1 | 72 | Full name of FOSDEM | **Wrong as printed.** A "European Meeting" of developers, not a "Conference": https://fosdem.org/about/ |
| 2 | 73 | Talk "Open Source Software at NASA", February 2023 | Confirmed: Steve Crawford, 5 February 2023: https://archive.fosdem.org/2023/schedule/event/nasa/ |
| 3 | 63 | Eviction "one day" after Valentine's Day; state finance building | **Broadly right, worth a nuance.** The deadline was 15 February and the building was a former federal finance office: https://www.lalibre.be/belgique/societe/2023/02/09/schaerbeek-le-palais-des-droits-sera-vide-pour-le-15-fevrier-J4FJQRA6UBGYNA2I4KKPDM27LA/ . But buses began moving residents on 14 February itself: https://brusselstimes.com/370803/evacuation-of-schaerbeek-squat-buses-take-residents-to-new-shelters |
| 4 | 10 | De Gaulle "followed suit" in the third person | **Half true.** The memoirs mix "je" as narrator with a third-person heroic figure: https://www.lettresvolees.fr/degaulle/documents/Conference_Marc_Hersant.pdf . Suggest "in part" |
| 5 | 7 | ≡ as a currency sign | **Doubtful.** Ether uses capital Xi, Ξ: https://en.wikipedia.org/wiki/Xi_(letter) |
| 6 | 53 | Namur as a "public university" | **Looks wrong.** Listed as private: https://www.unirank.org/be/uni/university-of-namur . This is a directory, not an official source: confirm with the university |
| 7 | 108 | *The Daughters of Water*: bronze, 1951, installed after the photograph | Plausible. RTBF (May 2025) says bronze, installed in the 1950s at the casino, later in the basin of this same park, then moved elsewhere in it: https://www.rtbf.be/article/lifting-en-profondeur-pour-une-serie-d-uvres-de-la-ville-de-namur-11554946 . So it was probably *moved* to this spot rather than new to the park. The bronze is a recast. I found no source for the year 1951 |
| 8 | 47 | Zinneke Rescue Mission "to be preceded by Mission Enrollment" | Confirmed; the odd-looking order is right: https://devfolio.co/projects/mission-enrollment-b9f4 |

**Not checked.** The mint transaction and the domain registration date (both sites are blocked from here), "454 photographs" on Instagram (p. 52), and whether the marketplaces on p. 46 are still online. Test those links before v1.0.0.

## 5. Checked and correct
- All 33 page numbers in the contents.
- 263 tokens, numbered 1 to 263, none missing or repeated.
- Day number equals date for all 263.
- Location and year tables (pp. 106, 107, 128).
- Place and date on every dated plate caption.
- 263 is prime; 22 February 2016 was the Lantern Festival (p. 85).
- The chapter total of 32 (p. 4).
