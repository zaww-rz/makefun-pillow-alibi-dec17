# At 7:04, the Pillow Hit Back

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/zaww-rz/makefun-pillow-alibi-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/zaww-rz/makefun-pillow-alibi-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![verify](https://github.com/zaww-rz/makefun-pillow-alibi-dec17/actions/workflows/verify.yml/badge.svg)](https://github.com/zaww-rz/makefun-pillow-alibi-dec17/actions/workflows/verify.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

One funny line in the voice of a pillow defending itself for making its
owner late — a courtroom alibi, a three-year grudge, and a punch word last.

> Your Honor, I'm the pillow he punched flat for 3 years; at 7:04 he hit snooze a sixth time, so I hit back—snooze.

## Run

```bash
python3 main.py
```

Writes the entry (one line, 1–160 characters, trailing newline) to
`/output/entry.txt`, falling back to `output/entry.txt` if `/output` is not
writable.

## Test

```bash
python3 -m pytest -q
```

Checks the character bounds, single-line shape, on-subject pillow voice, and
the trailing newline.
