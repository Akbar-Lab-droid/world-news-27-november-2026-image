# World News — 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Akbar-Lab-Droid/world-news-27-november-2026-image/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Akbar-Lab-Droid/world-news-27-november-2026-image/reward.svg)](https://make.fun/c/news-image-20261127)

A one-image summary of the world's news on Friday 27 November 2026,
built for the [make.fun](https://make.fun/c/news-image-20261127) bounty
"Sum up 27 November's world news in one image".

## The image

`entry.png` is a 1024x1024 broadsheet front page, drawn with PIL in
`draw.py`. Lead story: an Iranian drone strike on Kuwait killed two
Italian technicians, with Italy and Kuwait blaming Iran and Tehran
denying any role. Also inside: Israel's strikes in Gaza, UK net
migration falling to 77,000, the Macy's Thanksgiving parade postponed
by storm, and 12 more verified stories from the day.

## How it runs

`main.py` uses only the Python standard library. It copies the
committed `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`
when set). Running it twice writes identical bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
