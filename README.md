# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/aaa12138000-design/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/aaa12138000-design/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A newspaper front page summing up the world's news of Sunday 29 November 2026: Spain votes in a snap general election, the KMT wins Taiwan's local elections, Labor is routed in Victoria, Russian drones kill ten in Ukraine, armed men seize a cargo ship off Yemen, and Netanyahu and Eisenkot hold unity talks. See SOURCES.md for the reporting behind each story.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png`: a single 1024×1024 PNG (121,602 bytes), rendered at build time by `gen_image.py` from the verified stories in `SOURCES.md`. The shipped program is stdlib-only and copies the image byte-for-byte, so the sandboxed run is deterministic and needs no network.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
