# Direction 2, learning: state

**2026-12-24, 01:30 Paris. The one final reading is done (2022-01-01 to 2026-08-31): `learning_trees_4h` HOLDS by the two conditions written before, and weakly. It dies at 15 bps a side, lost a little in 2022 and 2026, and earned nearly everything in 2023 and 2024. These years are now used: nothing is tried on them again, `keep` included.**

## The final reading (`final.py read`, once, exit 0; `tables/final.json`)
Condition: Sharpe at least 0.5 at 9.5 bps with funding, and above 0 one hour late, on BOTH of the first two lines.
| | 9.5 bps (t) | One hour late | 12 bps | 15 bps | 20 bps | 2022, 23, 24, 25, 26 to Aug |
|---|---|---|---|---|---|---|
| **Kraken Futures, mark price** (from 2022-03-22) | **1.13 (2.4)** | **0.47** | 0.69 | 0.16 | -0.73 | -0.24, 2.29, 3.48, 0.37, -0.61 |
| **Binance, closes** | **1.16 (2.5)** | **0.36** | 0.69 | 0.13 | -0.80 | -0.14, 2.70, 3.53, 0.38, -0.60 |
| Beside: Kraken, last trades | 0.53 (1.1) | 0.33 | 0.06 | -0.49 | -1.43 | -1.19, 0.84, 3.22, 0.26, -0.66 |
| Beside: Kraken, first trade after the signal, **corrected** (see below) | 0.63 (1.4) | 0.12 | 0.17 | -0.39 | -1.33 | -0.76, 1.71, 2.96, 0.04, -0.75 |
| Beside: signals from Kraken's own hours, at the mark | 0.95 (2.0) | 0.30 | 0.52 | 0.00 | -0.87 | -0.84, 1.48, 3.27, 0.50, -0.43 |

**Correction of that line (2026-12-24, `first_trade.py`, `tables/first_trade.md`).** A Kraken Futures trade candle opens at the close of the candle before (found by direction 11, checked here), so the line published first was made on the last trade BEFORE the signal. Now: the close of the first later minute with a trade, same positions, nothing taught again; with the old prices they give the old line back exactly.
| | 9.5 bps (t) | One hour late | 12 bps | 15 bps | 20 bps | 2022 | 2023 | 2024 | 2025 | 2026 to Aug |
|---|---|---|---|---|---|---|---|---|---|---|
| as published | 0.46 (1.0) | 0.29 | -0.01 | -0.56 | -1.50 | -1.33 | 0.74 | 3.07 | 0.26 | -0.66 |
| **corrected** | **0.63 (1.4)** | **0.12** | 0.17 | -0.39 | -1.33 | -0.76 | 1.71 | 2.96 | 0.04 | -0.75 |

- Expected before: nearer to the mark's 1.13 than to 0.46. **Wrong:** the fault explains 0.17 of the 0.67 between them. The rest is not explained, and not looked for: nothing else is computed on these years.
- `tables/final.json`'s "hours without a trade" (0.1 to 1.5 of 100) counted SPOT's silence: the joined files keep spot's volume. On Kraken Futures: 24.1 of 100 in 2022, 18.2 in 2023, 2.9 in 2024, 1.5 in 2025, 0.6 in 2026. When there is a trade in the hour, half come in the first minute, 9 in 10 within 17.
- It decided nothing and does not now: the mark is the judge; the verdict stays "holds, weakly". Results to 2021 stand: Kraken spot's candles do not have the fault (open = the close before in 11 hours of 100).

From the saved daily series, computed after the result, deciding nothing: worst fall at full size 42 % (mark), 43 % (Binance); without its 20 best days Sharpe -0.09 and 0.02 (to 2021 the same test left 3.11); link with the bot 0.32 a day; beside the bot, a quarter of the risk: 1.49 -> 1.68 (mark), 1.59 -> 1.73 (Binance). Longs and shorts apart: not in the output, not computed.
**Reading:** the gain per dollar traded fell from about 25 bps to 16, against 9.5 paid. The bet is probably real and much smaller than to 2021; whether it pays depends on a cost nobody has measured yet on Kraken Futures.

## What it is
Every hour, for each coin, a model taught on the past only weighs 40 signals made from prices and volumes, and says how large the move of the next 4 hours will be and which way. The bot enters when the expected gain passes the 19 bps of going in and out, and leaves when the expected way changes. Rules and settings: `walk.py`'s header, committed before the results. No number was tuned.

## First table (2018-04 to 2021-12, 9.5 bps a side and funding, fast.py of 2026-12-24; all in `tables/table.md`)
| Model, hours ahead | Sharpe on Binance's closes | On Kraken's last trades | Passes |
|---|---|---|---|
| linear 1 / 4 / 8 / 24 | 2.30 / 2.12 / 1.28 / -1.22 | 0.72 / 0.93 / 0.59 / -0.94 | none |
| trees 1 | 3.32 | 1.72 | yes |
| **trees 4** | **3.80 (t 7.4)** | **3.01 (t 5.8)** | **yes: the candidate** |
| trees 8 | 2.27 | 1.80 | yes |
| trees 24 | -0.15 | -0.19 | no |

**Size** is well said (rank correlation 0.36 to 0.47; the largest fifth caught 41 to 48 times in 100, chance 20), but the last 24 hours' swing alone does nearly as well (39 to 46). **Way** is hardly said (4 hours: right 53.6 of 100, 58.2 on the tenth it expects most of), and that is enough.

## Could its prices be had? (`had.py`, `tables/had.md`)
| Filled at | 9.5 bps (t) | 15 bps | 20 bps | One hour late |
|---|---|---|---|---|
| Binance, average of the 1st minute after the signal | 3.68 (7.1) | 2.30 | 1.02 | 2.81 |
| of the 5th minute | 2.96 (5.7) | 1.55 | 0.26 | 2.40 |
| Kraken, first trade after the signal | 3.25 (6.3) | 2.00 | 0.85 | 2.65 |

Signals from Kraken's own hours, without volumes, the trees taught on Binance: 3.68 and 3.78 on the first and last of these lines. The bot would not need Binance's prices.

## On coins picked without hindsight (rule 17: `at_the_time.py`, `tables/at_the_time_*.json`)
Binance's closes, settings unchanged. The first minute was not checked for these coins.
| | Sharpe (t) | One hour late | 15 bps | 20 bps | Coins traded, of them earning before costs |
|---|---|---|---|---|---|
| `list`: taught and traded on the 25 most traded of each day, removed ones in | 4.82 (9.4) | 2.79 | 3.27 | 1.84 | 100, 94 |
| `unseen`: the candidate's teaching, traded only on coins it never saw | 4.48 (8.7) | 3.08 | 3.04 | 1.73 | 82, 77 |

Per dollar traded on `list`: our coins 26.1 bps, the others 27.7. Our 25 do not flatter this one. 5 of the 100 coins had left Binance by 2021-12.

**Only coins with a Binance perpetual open at that hour** (`perpetual.py`, from 2020-01, where the archive starts): 5.14 on the list of the day (one hour late 2.18), 5.08 on coins never seen (3.28), against 5.06 and 4.71 with no condition on the same days. Of the list, 60 of 100 had one in early 2020, 86 in the spring, 94 to 99 after. 2018 and 2019 cannot be judged this way.

## Two oddities, explained (`lags.py`)
- `unseen` does not repeat the candidate's sayings exactly on our coins (correlation 0.97): the signals are equal, the order of the coins changes which rows the trees draw.
- The gain comes mostly in the first two hours, the second as large as the first: the prices do it without any model (an hour's move is partly undone in the 1st and the 2nd hour after, links -0.031 and -0.026, then -0.002). The model's link fades smoothly (0.060, 0.051, 0.033, 0.024), alike on Kraken.

## Back or on (`tables/back_or_on.md`, for direction 5)
64 trades of 100 go against the coin's last 4 hours (55.9 bps a trade before costs), 35 go with them (45.5). After entry both kinds move their way at once (10 and 7 bps in the 1st hour on average): a resting order would miss a part of it.

## Other attempts to break it (`doubt.py`, `doubt2.py`, `seeds.py`, `minutes_late.py`: checks, nothing chosen on them)
| Doubt | Answer |
|---|---|
| A leak | everything rebuilt from data ending 2021-02-10: 56,091 sayings, difference 0 |
| Clocks of the two venues | same hour (correlation 0.95 to 0.99, neighbours about -0.03) |
| The judge | recomputed another way, without funding: 3.84 against 3.80 |
| Random signs | the trees lose at the four horizons (Sharpe -1.2 to -2.9), and so do the linear ones |
| Only coins that survived | longs 3.23, shorts 1.84, holding all 0.94; all 20 coins earn |
| A few days | without the best 20: 3.11; every half-year above 1.1 |
| Luck of the seed (older fast.py) | three others: 4.00, 3.99, 3.92 |
| One family of signals (older fast.py) | without the calendar 3.93, the market 3.15, volumes 3.88, the coin's own moves 2.94 |
| Neighbouring settings, a third lower and higher, and taught on 2 years only | 17 of 17 pass (Binance minute 1: Sharpe 3.22 to 3.86; Kraken, first trade after: 2.78 to 3.49; `tables/neighbours.md`) |

## Distance to 2 % a day
Alone, at a 20 % worst fall: 0.18 % a day on Kraken, 0.26 % on Binance. The bot with a quarter of the risk in it: 0.23 -> about 0.32 % (Kraken). Closer: other bets not linked to this one; a lower cost.

## What is weak
- **Cost**: at 20 bps a side about 1 is left, less if filled later than the first minute.
- **Speed**: Sharpe 2.9 one hour late, 0.9 two hours late, 0 at three (Binance).
- Much of it is one bet on all coins at once (that bet alone: 2.57); its worst fall at full size is 45 %.
- 2018 on Kraken: 0.92.
- To 2021 the prices are spot's, not the perpetual's.

## Trading less (`less.py`, variant 22, for after the final read)
Stay in until the expected gain the other way passes 19 bps: 39 of 100 dollars traded less; at 15 bps Sharpe 3.11 against 2.30, at 20 bps 2.41 against 1.02 (Binance, minute 1). Money always at work.

On the coins most traded at the time (rule 17, closes): 5.27 against 4.82, at 20 bps 3.51 against 1.84; on coins never seen 4.78 against 4.48, at 20 bps 3.17 against 1.73. All after the candidate's results, on the same days.

## The others' signals added (crossing 11, `together.py`, `tables/together.md`): no set adds
Asked before: +0.3 on both venues. Sharpe on Binance's minute 1 / Kraken's first trade after: candidate 3.68 / 3.25; Coinbase gap 3.37 / 3.08; 26 crowd signals 3.63 / 3.27; 87 patterns 3.83 / 3.46; all 3.58 / 3.23. Differences of the size another seed makes. What limits this bet to 2021 is not more signals of this kind; trading less moved it more than all of them.

**Events and state (variant 23; 11 dated-event files and direction 8's 3 state files), `luck.py`: just under the condition.** With seed 1: +0.35 / +0.43. Because the margin was thin, a second condition was written before: the mean of 4 seeds, +0.3 on both. It gives +0.26 / +0.28 (3.78 -> 4.04; 3.37 -> 3.65): no. But each of its 4 seeds is above each of the candidate's 4: probably a small real gain, mostly from the state files by their weight. A first run, thrown away, left each event on for good (their files write no end): 3.91 / 3.46. The other four sets were judged on one seed only.

## How the reading was prepared
`final.py fetch` has been run (2026-12-24, about 00:40 Paris; allowed by the study session): Binance's hours and Kraken Futures' mark price to 2026-08-31 are on this container's disk, outside git. Only dates and counts were printed, no price was shown or used. If the container restarts: about 3 minutes to fetch again. Known from the dates alone: the mark starts between 2022-03-22 and 2024-06-27, by coin; XMR has no signal after 2024-02-20 (it left Binance), ONDO none before mid-2025: those coins are then out of the market, their part of the money idle.

## What the bot would need to run it (in words; no build)
| Need | Measured or known (`live_needs.py`, on data to 2021) |
|---|---|
| Inputs | each coin's last 760 closed hours: open, high, low, close, value traded, number of trades, value bought by takers. Signals made from these equal the whole history's exactly. BTC is needed even when it is not traded |
| Work each hour | 0.05 s for the signals of 20 coins, 0.002 s for the sayings. The wait is for the closed candle, not for the computer |
| The model | two files of about 330 KB |
| Teaching, every 3 months | 23 s on one core for 415,000 hours x coins; needs the whole history kept (about 9 years, 25 coins). Taught outside the bot, checked, then given to it |
| Orders | one a coin and hour at most, as today, where the position changes: 22 to 26 trades a day, 3.6 to 4.4 times this strategy's money traded a day. In quickly: Sharpe 3.7 in the first minute, 3.0 in the fifth (to 2021) |
| Shorts | needed: 26 hours of 100, against 31 long |

Not known, in order of weight: the price really had on Kraken Futures in the first minute, and the cost there at this pace (at 20 bps little is left); whether the host can read Binance's hours, and how fast they close there. If it cannot: the same trees without volumes on Kraken's own hours did as well to 2021, on Kraken SPOT's hours; Kraken Futures' last trades were stale in 2022, so its mark price or spot would be the input, not tested. What to do when an input is missing: the rule says out, which pays a cost.

## Variants: 23
8 (2 models x 4 horizons); to be strict, the 4 cut signal sets and 3 seeds looked at; 2 with signals from Kraken's own hours; 5 with the others' signals (crossing 11, `together.py`; one of them run twice, its first run faulty); 1 trading less. Bar for up to 30: t 2.9. Neighbours and rule 17 are not variants and may not replace the candidate.

## Shared (`share/signals/`, fast.share_signal's format)
`learning_<linear|trees>_<1|4|8|24>h`: way = the trading rule's position (0 = out), size = the expected |move| over those hours, a fraction. `share/raw/learning_trees_<1|4|8|24>h_<move|size>.csv.gz` (`raw.py`): the raw expected move and size, every hour and coin, basis points. Can't leak: known at the hour's close, from a model taught on hours before its quarter.

## Not looked at
Other coins as teachers (308 fetched), several horizons together, 15 minutes.
