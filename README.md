# One Line to Your Past Self Before That Trade — entry by @guru-yankang

[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/myfufufafa/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/myfufufafa/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entered in [One Line to Your Past Self Before That Trade](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966).

## The line

> Past me, 3:41 a.m.: your 50x SOL long liquidates at $186.20 in 11 minutes — close it and keep the rent.

## How it works

`main.py` (Python 3 standard library only) reads the winning line from
`line.txt` and writes it byte for byte to `/output/entry.txt`. No randomness,
no clock, no network — the output is identical on every run.

## Files

- `main.py` — entrypoint (writes `/output/entry.txt`)
- `line.txt` — the one line
- `BRIEF.md` — research, benchmark, candidates, QC score (93/100)
- `CANDIDATES.md` — 10 candidates + pairwise duel audit
- `LICENSE` — MIT

## Verify

```sh
python3 main.py
python3 main.py
sha256sum /output/entry.txt   # identical both runs
```
