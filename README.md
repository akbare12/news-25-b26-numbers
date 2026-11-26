# The World in Numbers — 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b26-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b26-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A numbers-led front page for Wednesday 25 November 2026: 50 stories from
10 regions, led by three big-number heroes — Trump's 20% tariff on China,
the Kospi's 6.16% AI-chip selloff, and the first foreign astronaut aboard
Tiangong. Every story carries its key figure as a badge, with a region and
C / R / CL tag.

## How it is built

- `gen.py` renders `entry.png` (1024x640) at build time with Pillow.
- `main.py` is standard-library only: it copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR` for the grader.

## Verify

```sh
python3 gen.py
python3 main.py
```
