# Twins: pairs of coins that move together (direction 9; started 2026-12-24)
Rules, bar and variants: in each script's header, committed before its result. All to 2021-12-31; 2022 on not read. Prices: `fetch_hourly.py`
(Binance spot, hourly, 396 coins listed to 2021-12, dead ones in; 7 exchanged coins cut in two; no file after 2021-12 downloaded).

## State (2026-12-24, 00:30 Paris): one candidate, not checked by anyone else. 99 variants, bar t 3.3
**The candidate (`opening.py`, h): in the hour a coin leaves its 5 twins by 3 usual gaps (24-hour gap), bet against it for 60 minutes.** Decided at the hour's close, Binance prices,
after 9.5 bps a side and funding, on 15-minute bars:
| Coins | Bets a day | Won, of 100 | A bet after costs, at once / 15 min late | Sharpe | t | 15 min late: Sharpe, t | Double cost | 2018, 19, 20, 21 |
|---|---|---|---|---|---|---|---|---|
| **h) 50 most traded, price step 5 bps or less** | 2.9 | 56 | 34 / 17 bps | 3.19 | 6.44 | 1.83, 3.70 | 1.58 | 5.6, 3.0, 3.3, 1.4 |
| i) h with its twins the other way | 16.1 (sides) | 45 | 12 / 2 | 2.52 | 5.09 | 0.77, 1.56 | -1.02 | 5.4, 1.8, 1.8, 0.8 |
| j) ranks 51 to 100, not used to form the idea | 2.1 | 56 | 39 / 16 | 2.80 | 5.49 | 1.30, 2.55 | 1.61 | 5.2, 2.8, 2.2, 2.1 |
| k) the 25 coins the bot trades | 0.8 | 53 | 21 / 24 | 0.98 | 1.92 | 1.21, 2.37 | -0.10 | -0.1, 1.0, 1.0, 1.6 |

In money, each bet 10 % of a fixed account: h +40 % a year (15 min late +21 %), by year 67, 39, 32, 20, worst fall 13 %; j +33 %; **k +4.6 % a year**. Daily series: `opening_daily.csv.gz`.
Beside the bot (2.65), a quarter of the risk: h 3.29, j 3.13, k 2.83.

**What it is.** The gap to other coins matters, twins less: the coin's own 24-hour move without other coins gives t 2.4; five coins at random as twins (one draw) 5.6; the last hour's gap 5.8, but nothing 15 minutes late.
Not a bounce of the last trade (`first_hour.py`, 4,339 cases): 0 bps come back in the first minute, 11 in 5 minutes, 27 in 15, 57 in 60, above 0 each year. The 23 hours after add nothing on average.
**Neighbours of h:** usual gaps 2 and 4: t 4.3 and 6.4; held 30 and 90 minutes: 3.9 and 7.7. 15 minutes late, 2 usual gaps leaves t 0.2 and 30 minutes 1.3. None replaces the rule.

**What speaks against it**
- The idea was formed on h's own coins and years (`first_hour.py`): h's t is too high for that. j holds other coins, but the same years and the same market.
- It shrinks: 67, 39, 32, 20 % a year.
- k is weak: t 1.92; without its 5 best coins, or its 10 best days, Sharpe 0; with 2 usual gaps it loses.
- "One bar late" is 15 minutes here. One hour late nothing is left.
- 9.5 bps is what the bot pays on its own coins, not on small coins in a violent hour. The true spread then was not measured. Double cost leaves h 1.58.
- Many of these coins had no perpetual to 2021: half of the gain is shorts. How many Kraken lists was not checked for this list.
- The 1st of the month counts an open case as new (seen on reading the code): without that day, t 6.37 instead of 6.44.

## The way there
| Step | Variants | Answer |
|---|---|---|
| 1. The published rule (`twins.py`) | 22 | all fail: t from -1.73 to 0.64 (asked 2.9) |
| 2. Gaps made in hours (`fast_gaps.py`, a measure) | 48 | 1 to 4 hour gaps give back 9 to 28 bps an hour late, 38 asked. 24-hour gaps of 3 usual gaps: 79 bps, but 5 coins at random do as well (101) |
| 3. That case as money (`big_gap.py`) | 3 | meets the general bar on paper: with its twins t 4.55, one hour late Sharpe 0.32 |
| 4. Trying to break it (`break_it.py`) | 4 | held 24 hours, it does not stand |
| 5. The gap against its own moving average (`moving_gap.py`) | 6 | wide, 10 days: t 3.69, one hour late 0.49; the bot's 25 coins below 0 at 5, 10 and 30 days: fails its written condition |
| 6. The first hour, minute by minute (`first_hour.py`) | 6 | a steady return over the hour, not a bounce |
| 7. That hour alone (`opening.py`) | 4 + 6 controls | the candidate above |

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
The true spread in those hours; Kraken Futures' own prices; which of these coins Kraken lists; other minutes of decision than the full hour; limit orders to enter; pairs chosen by how often their gap closed.

## Next
The checker rebuilds h, j and k from raw prices. Then, only on the study session's yes, the one read of 2022-01-01 to 2026-08-31 (its script is not written; no price after 2021 was downloaded).
