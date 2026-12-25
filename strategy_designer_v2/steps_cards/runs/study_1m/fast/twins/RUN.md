# Twins: pairs of coins that move together (direction 9; started 2026-12-24)
Rules, bar and variants: in each script's header, committed before its result. All to 2021-12-31; 2022 on not read. Prices: `fetch_hourly.py`
(Binance spot, hourly, 396 coins listed to 2021-12, dead ones in; 7 exchanged coins cut in two; no file after 2021-12 downloaded).

## State (2026-12-24, closed): no candidate. Twins that part do not pay on what the bot can trade. 101 variants; 2022 on was never read
**The verdict of checker C on the first-hour bet: BROKEN** (`../checker_c/CHECKS.md`). My arithmetic was right (its rebuild gives t 7.74), the bets could not be had. I checked it on my own data and find no fault in it:
| h, 50 most traded | Bets | A bet after costs, at once / 15 min late | t | Sharpe |
|---|---|---|---|---|
| all | 4,339 | 38.6 / 21.5 bps | 6.81 / 3.90 | 3.40 / 1.95 |
| the coin had a dollar pair then | 3,144 | 25.7 / 11.5 | 4.19 / 2.08 | 2.10 / 1.04 |
| **the coin had a perpetual then (2020 and 2021)** | 1,567 | 20.5 / 2.0 | **2.07 / 0.23** | 1.46 / 0.16 |
| the same, ranks 51 to 100 | 836 | 15.4 / -3.5 | 1.00 / -0.22 | 0.71 / -0.16 |
| the same, 25 most traded at the time | 922 | 17.4 / 16.7 | 1.90 / 2.16 | 1.34 / 1.53 |
| the same, the bot's 25 | 676 | 15.8 / 22.2 | 1.22 / 1.63 | 0.86 / 1.15 |

My faults: 28 bets in 100 (74 in 2018) were on coins without a dollar pair, priced through their BTC pair; `fetch_hourly.py` said it, the rule's words and my messages did not. And I named the missing perpetuals as a weak point without
measuring them, when the checker's one line of count was enough to end it. Five coins at random do as well as the twins.
**For whoever looks again: from when can such an idea be judged?** (`perpetual_then.py`; Binance's perpetuals, whose archive starts 2020-01: 2019 counted as none) Bets on a coin with a perpetual at that date, of 100:
| | 2018 | 2019 | 2020 | 2021 |
|---|---|---|---|---|
| 50 most traded | 0 | 0 | 56 | 92 |
| ranks 51 to 100 | 0 | 0 | 3 | 70 |
| 25 most traded at the time | 0 | 0 | 84 | 97 |
| the bot's 25 | 0 | 0 | 87 | 96 |

So: from 2020 on the 25 most traded, from 2021 on the 50, and never before for a rule that sells. Two years or less cannot tell a Sharpe of 1 from luck: t reaches 1.4.

*What follows was written before the verdict.*

**The candidate (`opening.py`, h): in the hour a coin leaves its 5 twins by 3 usual gaps (24-hour gap), bet against it for 60 minutes.** Decided at the hour's close, Binance prices,
after 9.5 bps a side and funding, on 15-minute bars (figures of the corrected `fast.py`, below):
| Coins | Bets a day | Won, of 100 | A bet after costs, at once / 15 min late | Sharpe | t | 15 min late: Sharpe, t | Double cost | 2018, 19, 20, 21 |
|---|---|---|---|---|---|---|---|---|
| **h) 50 most traded, price step 5 bps or less** | 2.9 | 56 | 35 / 18 bps | 3.36 | 6.78 | 1.97, 3.98 | 1.71 | 5.6, 3.6, 3.3, 1.4 |
| i) h with its twins the other way | 16 (sides) | 45 | 12 / 3 | 2.70 | 5.46 | 0.91, 1.84 | -0.94 | 5.4, 2.4, 1.8, 0.8 |
| j) ranks 51 to 100, not used to form the idea | 2.1 | 56 | 39 / 17 | 2.85 | 5.59 | 1.35, 2.64 | 1.65 | 5.2, 3.1, 2.2, 2.1 |
| m) the 25 most traded at the time (rule 17: met) | 1.3 | 56 | 21 / 18 | 1.94 | 3.91 | 1.46, 2.94 | 0.37 | 2.5, 2.5, 1.4, 1.3 |
| k) the 25 coins the bot trades | 0.8 | 53 | 21 / 24 | 0.98 | 1.92 | 1.20, 2.35 | -0.10 | -0.1, 1.0, 1.0, 1.6 |

In money, each bet 10 % of a fixed account, a year: h +41 % (15 min late +23), by year 67, 45, 32, 20; j +34; m +11; **k +4.6**. Daily series: `opening_daily.csv.gz`.
**Distance to 2 % a day,** at a 20 % worst fall (size chosen knowing these days): h 0.29 % alone; the bot 0.23, with a quarter of the risk in h 0.28, j 0.32, m 0.26, k 0.25.
Closer would come first from the cost (19 of the 54 bps a bet), then from more coins (h and j are different coins); a lower threshold brings more bets but nothing 15 minutes late.

**What it is.** The gap to other coins matters, twins less: the coin's own 24-hour move without other coins gives t 2.4; five coins at random as twins (one draw) 5.6; the last hour's gap 5.9, but nothing 15 minutes late.
Not a bounce of the last trade (`first_hour.py`, 4,339 cases): 0 bps come back in the first minute, 11 in 5 minutes, 27 in 15, 57 in 60, above 0 each year. The 23 hours after add nothing on average.
**Neighbours of h:** usual gaps 2 and 4: t 4.3 and 6.4; held 30 and 90 minutes: 4.2 and 8.1. 15 minutes late, 2 usual gaps leaves t 0.2 and 30 minutes 1.7. None replaces the rule.

**What the bets really cost, to 2021** (`costs.py`; 900 of h's 4,339 bets drawn at random, Binance's record of every trade): a side = Kraken's fee of 5 bps + the half spread measured in the bet's hour.
| Coin's traded value a day, 30 days before | Bets of h | Half spread | A side | A bet at that cost, at once / 15 min late | t |
|---|---|---|---|---|---|
| under 5 million dollars | 1,913 | 7.2 bps | 12.2 | 52 / 31 bps | 6.25 / 3.64 |
| 5 to 20 | 906 | 5.3 | 10.3 | 34 / 22 | 2.91 / 1.90 |
| 20 to 100 | 890 | 2.8 | 7.8 | 12 / -1 | 1.17 / -0.13 |
| over 100 | 609 | 2.1 | 7.1 | 27 / 12 | 1.58 / 0.81 |
| all | 4,318 | 5.1 | - | 36 / 20 | 6.46 / 3.64 |

It keeps its bar at its measured cost, **but the small coins carry it**: over 20 million dollars a day nothing is sure. This is the LEAST it would have cost: Kraken's book is thinner than Binance's.
| t at once / 15 min late, a side at | 9.5 bps | 15 | 20 | 30 |
|---|---|---|---|---|
| h | 6.68 / 3.88 | 4.77 / 1.86 | 3.01 / 0.01 | -0.58 / -3.69 |
| j | 5.59 / 2.63 | 4.23 / 1.13 | 2.97 / -0.22 | 0.43 / -2.90 |
| m | 3.71 / 2.73 | 1.88 / 0.88 | 0.20 / -0.81 | -3.15 / -4.11 |
| k | 1.92 / 2.35 | 0.69 / 1.10 | -0.42 / -0.05 | -2.66 / -2.35 |

Size: 10,000 dollars taken in a coin under 5 million a day move it 12 bps on average and take 6 minutes (the middle case); 1,000 dollars about 1 minute.
Quantity bought once instead of a constant size (`opening_once.json`): h t 6.81, late 3.90; j 5.69, 2.82; m 3.74, 2.74; k 1.90, 2.25. The same.

**What speaks against it**
- The idea was formed on h's own coins and years (`first_hour.py`): h's t is too high for that. j holds other coins, but the same years and the same market.
- It shrinks: 67, 45, 32, 20 % a year.
- k is weak: t 1.92; without its 5 best coins, or its 10 best days, Sharpe 0; with 2 usual gaps it loses.
- "One bar late" is 15 minutes here. One hour late nothing is left.
- It lives on small coins (above), and 20 bps a side leave nothing 15 minutes late. Kraken's own spread on them was not measured.
- Many of these coins had no perpetual to 2021: half of the gain is shorts. How many Kraken lists was not checked for this list.
- The 1st of the month counts an open case as new (seen on reading the code): without that day, t 6.73 instead of 6.78.

## Following the coin that left (`follow.py`, asked by the study session): fails
The other side of step 4 below: with the coin, its twins the other way, one hour late, 24 hours. Thought of after the table, on the same coins, so its t is already too high.
| Coins | Sharpe | t (3.6 asked) | One more hour late | bps a dollar (cost 9.5) | 2018, 19, 20, 21 |
|---|---|---|---|---|---|
| the bot's 25, Kraken | 0.46 | 0.94 | 0.71 | 21 | 1.1, 0.1, -0.3, 0.7 |
| the bot's 25, Binance | 0.44 | 0.87 | 0.74 | 21 | -0.6, 0.1, 0.4, 0.9 |
| the 25 most traded at the time | -0.91 | -1.84 | -0.32 | -1 | -1.6, -1.1, -2.0, -0.4 |

Keeping the sides equal would cost 0.17 of the cost already charged. Distance to 2 % a day: 0.014 %.
**Same bet as the others?** (`overlap.py`) Of its coin-hours, 32 in 100 are in crowd's "excited" the same way, 51 in 100 in direction 1's lead; weekly gains go together at 0.30 and 0.46 (coin alone). In part, yes.
**Large coins or coins known to have survived?** (`follow_table.csv`) What the coin does against its twins in the 24 hours from one hour after the gap, + = goes on, bps, average of coin-hours:
| Rank by value at the time | All | The bot's coins | The others |
|---|---|---|---|
| 1 to 10 | +39 | +19 | +68 |
| 11 to 25 | -78 | -4 | -102 |
| 26 to 50 | -164 | +68 | -193 |
| 51 to 100 | -167 | +16 | -172 |

At the same rank, from the 11th on, the bot's coins do not come back and the others do: having been picked as alive in 2026 explains it more than size. Size counts too, for the ten largest.
Counted day by day the bot's coins do not go on either (-37 bps, t -1.9): the "going on" is a few long episodes. Hours of one episode are counted several times: these t are too high.
**A lead, not tried:** outside the ten largest, coins that ROSE away come back by 90 to 200 bps in the 24 hours starting an hour later (fallen ones 9 to 49). It needs shorts on small coins, which the bot could not have then.

## Corrected on the way
- `fast.py` (study session): a short is no longer paid a funding rate nobody recorded. All scripts rerun; no conclusion moved (tables below: before it; the .json files: after).
- `opening.py`: a few bets opened in a month's last hour had no later price to end on (ALGO, BAND, GXS in h). The month after is now fetched: h t 6.42 to 6.78, j 5.48 to 5.59, k and m unchanged. In j, bets on APPC, DOCK, ICN still end late (712 bars of 12,883, 0.008 of its 13.5 bets of gain).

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
| 8. Following the coin that left (`follow.py`) | 2 | fails |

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
Kraken's own spread and prices; which of these coins it listed at each date; other minutes of decision than the full hour; limit orders to enter; pairs chosen by how often their gap closed.

## Shared
`share/signals/` (common format, to 2021): `opening_top50`, `opening_51_100`, `opening_top25`, `opening_ours` (against the coin, 1 hour, known at the hour's close), `gap_ours` (the coin's side, 24 hours; failed). Can't leak: closed bars, lists from past months.

## The final reading
Not granted, not run. Its script was written and proven on 2021 before the verdict arrived, then removed: it is in git at commit 68678313202 (`twins/final.py`), with how to find Kraken's closed contracts.

**Exchanged coins in the 2022-24 run of `wide` (`../recent/`; asked 2026-12-25, dig 19): none was in a pair across its stop.** `twins.split()` cuts all nine names that stop and restart in 2020-12 to 2024-12 (BNX, COCOS, DREP, BTCST, SUN, VIDT, QUICK, STRAX, LUNA) into two coins. BNX was among the 50 most traded for the first half of 2023, but in none of the closest pairs. Checked on the prices fetched again (`recent/fetch.py all`), six base rules.
