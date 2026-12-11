# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/2107906587/btc-tomorrow-one-line-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/2107906587/btc-tomorrow-one-line-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

## Entry

The entry is 113 characters — inside the 1–160 character gate, with room to spare and no filler:

```
BTC closes tomorrow at $45,900 as spot ETF outflows accelerate after the Fed's hawkish hike drains risk appetite.
```

## Why this line

BTC was trading near $46,600 on 2026-12-11, down about 4% in a day and roughly 10% on the week, after the Federal Reserve raised its key rate on 2026-12-09. The call takes the tape at its word: momentum is down, not bouncing. The $45,900 close sits just below the day's low area and above the $45,000 round-number magnet — a specific, falsifiable level, not a vague "lower". The catalyst is spot Bitcoin ETF outflows, the first net outflow of the week, tied to the Fed's hawkish hike draining risk appetite. It is one sentence, one exact price, one named catalyst, with conviction and no hedge.

## How it works

`main.py` (standard library only) holds the entry in the `ENTRY` constant, validates it (non-empty, 1–160 characters, a single sentence), then writes it atomically to `/output/entry.txt`: it creates a temporary file with `tempfile.mkstemp` in the same directory, flushes and `fsync`s it, widens its mode to `0644` with `os.chmod` (mkstemp defaults to `0600`, which the grader — running as another user — could not read), and moves it into place with `os.replace`. Finally it reads the file back and verifies the contents match `ENTRY` character for character and the permissions are exactly `0644`.

## Run

```sh
python3 main.py
```
