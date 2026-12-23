# Twins: pairs of coins that move together (direction 9; started 2026-12-24)
Rules, bar and variants: in each script's header, committed before its result. All to 2021-12-31; 2022 on not read. Prices: `fetch_hourly.py`
(Binance spot, hourly, 396 coins listed to 2021-12, dead ones in; 7 exchanged coins cut in two; no file after 2021-12 downloaded).

## State (2026-12-24, 00:30 Paris): no candidate. 77 variants
| Step | Variants | Answer |
|---|---|---|
| 1. The published rule (`twins.py`) | 22 | all fail: t from -1.73 to 0.64 (asked 2.9) |
| 2. Gaps made in hours (`fast_gaps.py`, a measure) | 48 | 1 to 4 hour gaps give back 9 to 28 bps an hour late, 38 asked. 24-hour gaps of 3 usual gaps: 79 bps, but 5 coins at random do as well (101) |
| 3. That case as money (`big_gap.py`) | 3 | meets the general bar on paper: with its twins t 4.55, one hour late Sharpe 0.32 |
| 4. Trying to break it (`break_it.py`) | 4 | it does not stand |

**1. Most gaps never close.** Wide list (50 most traded, dead coins in), acting every 4 hours, for one pair trade, bps of one side's money, 38 of cost taken:
| Learning / trading | Trades | Came back: share, gain | Never back: share, gain | Average | Sharpe | One bar late |
|---|---|---|---|---|---|---|
| 12 / 6 months | 191 | 48 %, +4,452 | 52 %, -17,446 | -6,898 | -0.88 | -0.87 |
| 3 / 1 months | 1,023 | 35 %, +1,730 | 65 %, -1,004 | -55 | -0.40 | -0.74 |

It wins 57 to 62 times in 100 and loses money: seldom but huge losses (a coin sold that is multiplied by several). Dead coins are not the loss (under 1 trade in 100
ends by a coin gone): coins that RISE without their twin are. A stop at 4 swings or a 7-day limit cuts the losses and the wins alike: Sharpe -0.85 to -0.25 on the wide list.
On our 25 surviving coins (flattered): -0.58 to 0.29. Being twins helps little: all pairs together lose too (-323 bps a trade against -55, 3 / 1 months).

**3 and 4. The 24-hour gap.** Bet against a coin that left its twins by 3 usual gaps in 24 hours, for 24 hours:
| Coins | Sharpe | t | One hour late | bps a dollar, at once / late (cost 9.5) | 2018, 2019, 2020, 2021 |
|---|---|---|---|---|---|
| a) 50 most traded | 2.25 | 4.55 | 0.32 | 28.3 / 11.2 | 5.2, 5.0, 1.1, 0.1 |
| d) price step 5 bps or less | 2.02 | 4.08 | 0.12 | 25.9 / 9.3 | 5.4, 3.4, 0.9, 0.2 |
| e) price step 2 bps or less | 1.67 | 3.38 | -0.05 | 24.9 / 7.9 | 4.3, 2.3, 2.3, 0.1 |
| f) the 25 coins the bot trades, Binance prices | -0.86 | -1.69 | -1.42 | -10.2 / -21.0 | -0.2, -0.9, -1.1, -1.2 |
| g) the same, Kraken prices | -0.88 | -1.77 | -1.24 | -13.6 / -21.1 | -2.1, -1.1, 0.0, -1.1 |

(a) and (d) meet the general bar to the letter. Not proposed, because: (e) one hour late earns 7.9 bps, under the 9.5 asked before the check; it was gone by 2021; it LOSES on the
coins the bot trades; coins at random replace the twins as well. My suspicion (coins of a few satoshis) was only partly right: they earn the most a dollar, but finely priced coins
earn too when entered at once. The shorts on such coins could mostly not be had to 2021, and 9.5 bps is too low a cost for them.

## Limits of these figures
`fast.py` brings each side back to equal money every bar for free; the pair table holds units. They agree on the sign except `wide 1h 3/1` (+30 bps a trade, Sharpe -0.06).
The wide list starts with 10 to 12 finely priced coins in 2018. 12 months of learning on it leave 3 years only (2019 to 2021).

## Not looked at
What the first hour after the gap holds, minute by minute; a gap measured against a moving average instead of from the renewal; the opposite bet; pairs chosen by how often their gap closed.
