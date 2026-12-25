# The bot's money by year: being right, the drift, the cost (asked by the study session, 25 December 2026, 16:49 Paris)

# Written before any figure
**What it must prove or break:** "for the bot the being right held; what left is the market's rise under its longs" (`RUN.md`, point 3). **A weakness of that sentence, seen before starting:** the split there (+27 to -8 bps a dollar) took the average move of the good and of the hard years as a whole, known only afterwards. A long held through a falling year is then "bad market", not "wrong". That may be the whole finding.

**The account.** Two books: the replay (finding 82, whole records, from 2018-09) and v8 (filed weights, from 2018; chosen knowing these years). 25 coins, spot, size 1, no funding. For a coin and a day: p = the net position held at the close before (all strategies added), m = the coin's move of the day.
> gain at our cost = **(a) being right** + **(b1) drift, common market** + **(b2) drift, the coin's own** + **(i) inside the day** - **(c) our cost**
- *(b)* = p x the coin's normal drift; *(b1)* = p x the average coin's drift; *(b2)* = p x (the coin's drift less the average coin's).
- *(a)* = p x (m less the normal drift).
- *(i)* = what the record earned before cost less p x m: the trades made during the day by the hourly and 4-hour strategies. It belongs to neither; shown apart.
- *(c)*: `spread/by_coin.csv`, every strategy's trade charged.

**Three ways to say "normal", all shown:**
1. **Known at the time (THE ONE THAT DECIDES):** the average daily move of the 365 days before (90 at least), for the average coin and for the coin.
2. **The year's own average**, known afterwards: hides a loss as "market". For comparison.
3. **By the position instead of the drift** (mine, added): the bot's *usual* position in the coin, its average over the 365 days before; *(b)* = usual position x the day's move, *(a)* = (position less the usual one) x the move. It asks: did changing the position pay, whatever the market did? It needs no guess on drift.

**Read:** bps of the account a day, and bps per dollar held; by year; long and short apart; errors by months.
**The mark.** *The being right held* if, for the replay, (a) known at the time is above 0 in 2022, in 2025 and in 2026, and the three together 2 errors above 0. *It hangs on the word* if ways 1 and 2 give different answers to that. *It is broken* if (a) known at the time falls from the good years (2019, 20, 21, 23, 24) to the hard ones by more than 2 errors.
**Findings 46 and 86** (a hedge adds nothing): the hedge gives back (b1) as it came, year by year. It must be small beside (a), or change sign from year to year. Shown: net position x the average coin's real move, by year.
**Expected.** Way 1: (a) far under 0 for the longs of 2022 (the past year's drift was large: +30 bps a day), above 0 for the shorts; together about 0 in 2022, a little above in 2025, under 1 error for the three. Way 2: above 0, 2 errors. **So: it hangs on the word, and my sentence was too strong.** Way 3: above 0 in 2022, near 0 in 2025-26. v8: the same, weaker in 2025-26.
**Variants:** 3 ways x 2 books; the mark on one.
**Why this can't leak:** ways 1 and 3 read days before the day; way 2 is said to know the year. Nothing after 2026-08-31.

> **After the checker (part 36, finding 91; told by the study session, 25 December, 16:58 Paris):** the figures hold, also with another drift. Two readings to add. (1) **Do not quote "4 errors" for v8:** the hard years were picked because they were the worst; with a constant skill, the three lowest of nine years give a gap of 32 bps a dollar by themselves, against v8's 49. (2) What fell is the **timing of the market** (a dollar held: v8 36 to -13, replay 39 to 8), not the **choice of coins** (9 to 9, 5 to 5). The same caution holds for the replay's 1.8 and 2.5 errors below.

# What came (25 December, 16:51 Paris; `why.py`, `tables/why.csv`, `tables/why.json`)
**My sentence does not stand. "Being right" is above 0 in each hard year for the replay (2.4 errors together, the mark is met), but it is less than half of what it was, and it is the larger part of the loss. 2022 carries it: in 2025-26 it is not told from 0, and the fall from the good years is 2.5 errors. For v8 it fell by nine tenths, 4 errors.** The parts add up to the gain, to 0.004 bps a day (replay) and 0.2 (v8).

## The replay, by the way that decides (drift known at the time); bps of the account a day at size 1 (error)
| | (a) Being right | (b1) Market's drift | (b2) Coin's own | (i) Inside the day | (c) Cost | **Gain at our cost** | (a) a dollar held |
|---|---|---|---|---|---|---|---|
| 2018 (from September) | +3.10 (1.13) | +0.04 | +0.05 | +0.83 (0.73) | -0.94 | +3.09 (1.63) | +95 (34) |
| 2019 | +1.11 (1.01) | -0.10 | +0.02 | +1.73 (0.71) | -0.94 | +1.83 (0.69) | +33 (30) |
| 2020 | +3.68 (1.24) | +0.50 | -0.03 | +0.65 (0.56) | -0.92 | +3.88 (0.92) | +93 (31) |
| 2021 | +1.00 (1.03) | +1.16 | -0.08 | +0.69 (0.46) | -0.67 | +2.11 (1.06) | +42 (43) |
| **2022** | **+1.64 (0.59)** | -0.15 | +0.02 | +0.47 (0.24) | -0.87 | +1.11 (0.52) | **+52 (19)** |
| 2023 | +1.43 (0.65) | +0.08 | +0.04 | +0.43 (0.35) | -1.12 | +0.86 (0.80) | +34 (16) |
| 2024 | +2.16 (1.36) | +0.66 | -0.10 | +0.37 (0.46) | -0.63 | +2.45 (1.28) | +55 (35) |
| **2025** | **+0.16 (0.47)** | +0.33 | -0.01 | +0.57 (0.26) | -0.53 | +0.52 (0.56) | **+5 (14)** |
| **2026** | **+0.61 (0.61)** | -0.10 | +0.15 | +0.20 (0.17) | -0.70 | +0.16 (0.45) | **+14 (14)** |
| Good: 2019-21, 23, 24 | +1.88 (0.50) | +0.46 | -0.03 | +0.77 | -0.85 | +2.23 (0.45) | +53 (14) |
| **Hard: 2022, 25, 26** | **+0.83 (0.34)** | +0.04 | +0.04 | +0.44 | -0.70 | +0.65 (0.32) | **+23 (10)** |
| 2025-26 | +0.34 (0.38) | +0.16 | +0.05 | +0.42 | -0.59 | +0.38 (0.38) | +9 (10) |

## v8, the same (chosen knowing these years)
| | (a) | (b1) + (b2) | (i) | (c) | Gain | (a) a dollar held |
|---|---|---|---|---|---|---|
| Good years | +6.70 (1.51) | +1.73 | +0.29 | -1.01 | +7.70 (1.59) | +55 (12) |
| 2022 | +1.64 (1.29) | -0.04 | +0.03 | -1.00 | +0.63 (1.40) | +20 (16) |
| 2025 | -1.13 (1.26) | +1.35 | +0.93 | -0.73 | +0.42 (1.48) | -10 (12) |
| 2026 | +1.09 (1.08) | -0.14 | +0.77 | -1.00 | +0.72 (1.02) | +8 (8) |
| **Hard years** | **+0.46 (0.76)** | +0.46 | +0.55 | -0.90 | +0.57 (0.80) | **+4 (7)** |

## Where did the money go? Good years less hard, bps of the account a day
| | Lost in all | Being right | Drift, market and own | Inside the day | Cost (saved) |
|---|---|---|---|---|---|
| **Replay, known at the time** | 1.58 | **1.05** | 0.35 | 0.33 | -0.15 |
| Replay, the year's own average | 1.58 | 0.56 | **0.83** | 0.33 | -0.15 |
| **v8, known at the time** | 7.13 | **6.24** | 1.27 | -0.26 | -0.11 |
| v8, the year's own average | 7.13 | **4.57** | 2.95 | -0.26 | -0.11 |

**It hangs on the word for the replay, and my sentence took the soft word.** With each year's own average, known afterwards, the drift is the larger loss: that is what "+27 to -8" said. With what one could know, being right is two thirds of it. For v8 being right is the larger loss whichever word is used.

## Being right a dollar held, good years to hard: did it fall?
| | Known at the time (decides) | The year's own average | By the usual position |
|---|---|---|---|
| Replay | 53 to 23: -29 (16), 1.8 errors | 45 to 29: -16 (16) | 47 to 31: -17 (13) |
| Replay, to 2025-26 alone (read after) | 53 to 9: **-44 (17), 2.5** | 45 to 15: -30 (17), 1.8 | 47 to 17: -31 (14), 2.2 |
| **v8** | 55 to 4: **-50 (13), 4.0** | 46 to 11: -36 (13), 2.8 | 51 to 14: -37 (11), 3.3 |

**The marks, for the replay.** *Held:* (a) above 0 in 2022, 2025 and 2026, together 2.4 errors: **met**, by all three ways (2.4, 2.8, 4.0 errors). *Broken* (a fall over 2 errors): **not met**, 1.8. So by the letter "there is still some being right in the hard years" is shown, and "it did not fall" is not: it halved, at 1.8 errors, and v8's fell beyond doubt.

## Longs and shorts, (a) a dollar held, known at the time
| | Good years | 2022 | 2025 | 2026 | Hard years |
|---|---|---|---|---|---|
| Replay, longs | +62 (17) | +43 (33) | +8 (17) | +19 (20) | +22 (14) |
| Replay, shorts | +10 (12) | **+75 (30)** | -6 (33) | +1 (15) | +26 (17) |
| v8, longs | +59 (15) | -8 (22) | -18 (14) | +10 (13) | -6 (9) |
| v8, shorts | +27 (15) | +81 (48) | +13 (21) | +1 (28) | +34 (21) |

- **The longs' being right is what fell, in both books** (62 to 22; 59 to -6). The shorts paid in 2022 and nothing since.
- The bot holds as much in the hard years as in the good (3.6 % of the account at size 1): it does not see them coming.

## How findings 46 and 86 (a hedge adds nothing) fit
Two hedges, two answers, replay, bps a day:
| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| Net held x the average coin's real move: what a hedge that follows it day by day takes away | +1.16 | +3.74 | +2.30 | **+1.40** | +1.74 | +2.64 | **+0.31** | **+0.41** |
| Of it, the year's average position x the average move: what a hedge of fixed size takes away | +0.17 | +1.20 | +1.00 | **-0.40** | +0.61 | +0.73 | **-0.15** | **-0.09** |

- **A fixed hedge** gives back 0.1 to 0.4 in the hard years and takes 0.2 to 1.2 in the others: it moves money between years, finding 46; in 2022 alone it helps, finding 86.
- **A hedge that follows the bot** would take away gain in every year, the hard ones too: the bot is more long on the days the market rises. Its choice of the market's day is part of its being right.
- And if the hard years' loss were mostly drift, a hedge would have repaired it. It did not: the same answer, from the other side.

## What is to be corrected
`RUN.md`, point 3 and one line of its register said that the bot's being right held and that the market's rise is what left. **Read instead: in the replay it halved (1.8 errors), what is told from 0 is 2022's, and in 2025-26 nothing is; in v8 it fell by nine tenths.** Facts A1 and B33 ("the being right shrank", "what shrank is the choice of days, on both sides") **stand**. Why the link looked level: it is one figure for 2022, 2025 and 2026 together, over an error of 0.011, and 2022 is good in it (over its need by year: 4.1, 2.5, 1.5; in 2020 to 2024 but 2022: 7.1, 2.8, 1.8, 6.3).

**Against what I expected.** Right: my sentence was too strong; it hangs on the word. Wrong: the longs of 2022 were not far under 0 for the replay (+43 a dollar): the drift known then was small already (-4 bps a day over the year, not +30); v8 is not "the same, weaker": it is far worse.
**Limits:** daily prices, so all trading inside the day is in (i), not in being right; every strategy's trade charged; the past year is one choice of "normal"; both books made knowing these years, v8 fully. The 2025-26 line of the falls was read after. **Variants:** 3 ways x 2 books, as written.

| Fact for the register (replaces the line on the bot's link in `RUN.md`) | Size and error | Years | Why | What it can serve | File |
|---|---|---|---|---|---|
| **The bot's being right halved in the hard years and is not told from 0 since 2025; v8's fell by nine tenths** | a dollar held a day, bps: replay 53 (14), 23 (10), 2025-26 9 (10); v8 55 (12), 4 (7) | 2018 to 2026-08, 25 coins | the longs, mostly; why, unknown | the loss is in the choice, not in the market's drift: no hedge repairs it | `prize/tables/why.csv` |
