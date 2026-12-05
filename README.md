# One Line to Your Past Self Before That Trade

make.fun entry for `u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966`
(account @guru-yankang).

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
