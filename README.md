# btc-tomorrow-sharpest-call

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/fynix39/btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/fynix39/btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the [make.fun bounty "BTC Tomorrow: Sharpest Price Call Wins"](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).

## What it does

`main.py` writes one sharp BTC price call for tomorrow to `/output/entry.txt`:
one direction, one price target, one named near-term catalyst, and one exact
invalidation level — in exactly two sentences, with no hedge words.

## The call

Bearish. Target **$44,000** (below the 24h low of $45,612); the call is dead
on a **daily close above $49,000** (just above the 24h high of $48,702).

The catalyst line is date-aware: the program reads the UTC date at runtime
and picks the catalyst for that day, because the final heat re-runs the
program on 9 Dec and "tomorrow" has to mean tomorrow on that day.

- **8 Dec** — tomorrow is Fed decision day: the Dec 9 rate hike lands with
  hawkish 2027 dots.
- **9 Dec** — markets digest the hike and Chair Warsh's hawkish guidance
  for 2027.
- **10 Dec** — November CPI prints hot and keeps the Fed hiking into 2027.
- **11 Dec and later** — the Fed's tightening path into 2027 keeps risk
  appetite under pressure.

Example (8 Dec, 165 characters):

> BTC slides toward $44,000 tomorrow as the Fed's Dec 9 rate hike lands with
> hawkish 2027 dots, extending the selloff. The call is dead on a daily close
> above $49,000.

## Run it

```sh
python3 main.py                 # today's UTC date
python3 main.py --date 2026-12-09   # test a specific date
```

Python 3.13, standard library only, no network, deterministic per date.
The output has no trailing newline and is 165–184 characters depending on
the date (gate: 1–400 characters).

## License

MIT — see [LICENSE](LICENSE).
