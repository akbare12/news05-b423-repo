# Saturday 5 December 2026 — World Front Page

[![bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b423-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b423-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

One 1024x1024 image summing up the world news of Saturday 5 December 2026:
31 numbered stories, 13 drawn scenes, 7 KPI figures, a world map whose pins
match the story numbers, an ALSO panel (stories 14-31) and a two-line
DATE CHECK box. Every story carries a status pill — CONFIRMED, REPORTED or
CLAIM — and a source label.

## Run

```sh
python3 gen.py            # render entry.png with Pillow (build time)
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # stdlib-only copy to out/entry.png
```

`main.py` uses only the Python standard library; the image is rendered at
build time by `gen.py` and committed as `entry.png`. Output is deterministic:
re-running `gen.py` reproduces the same image byte for byte.

## License

MIT — see `LICENSE`.
