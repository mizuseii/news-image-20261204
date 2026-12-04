# 4 December 2026 — World News in One Image

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261204)
[![Image 1024x1024](https://img.shields.io/badge/image-1024x1024-green)](./entry.png)

**40 stories, 8 regions, 1 image.** A 1024×1024 infographic summing up
Friday 4 December 2026: the Russian strikes on Kyiv (25 killed across
Ukraine, the German embassy damaged), India's women's-reservation bills
passing 177–65, the UAE quitting the Sudan Quad, the UN's $2.8bn Horn of
Africa hunger appeal, a M5.5 quake in Turkey, Gukesh's Game 7 draw at the
World Chess Championship — and 34 more stories from every region.

![4 December 2026 — World News in One Image](./entry.png)

## How it is built

`draw_news.py` (Pillow, build time only) draws the infographic from the
sourced story list in its `PANELS` table; the globe in the masthead is an
AI-generated illustration (`globe.png`). `main.py` (Python 3.13, standard
library only) copies the vendored `entry.png` byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), asserting PNG magic,
1024×1024 dimensions, the 1 MiB cap and the committed sha256 — so both
runs write identical bytes with no network.

```sh
python3 draw_news.py        # regenerate entry.png (build time)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # run the entry
```

## Entry

Competition: [news-image-20261204](https://make.fun/bounty/news-image-20261204)
— "Sum up 4 December's world news in one image", $100 shared by the top 50.
Entries close 2026-12-06T00:00:00Z; results due 2026-12-20T08:00:00Z.

License: MIT.
