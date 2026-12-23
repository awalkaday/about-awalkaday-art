# printlab, the workshop of Walking Memories

The small site for printlab.awalkaday.art once the finished book lives at book.awalkaday.art. Until then it is online at [awalkaday.github.io/printlab](https://awalkaday.github.io/printlab/).

This branch, `workshop`, grew out of `printlab` at v0.6.0: the history of the book lies underneath it. **Never merge it into `printlab` or `book`**, nor them into it: the files have nothing in common.

GitHub publishes one site per repository, and this repository publishes the book. A small second repository, `awalkaday/printlab`, only puts this branch online: after each merge here, run **Actions > Publish the workshop** there (`.github/workflows/pages.yml`).

`python3 build.py` writes the site into `_site/`. The page, its words and the list of versions are in `src/`.

For a new version of the book: add it at the top of `src/versions.json`, then run
`python3 compare.py old.pdf new.pdf v0.0.0` (needs Pillow, numpy and poppler-utils). It writes the picture of its 128 pages and says which pages changed or moved.

Photographs and writings: CC BY-NC-ND 4.0. Code: EUPL-1.2.

Words per month in "How the book grew": `python3 src/words.py > src/words.json`, run in a full clone of the book's repository.
