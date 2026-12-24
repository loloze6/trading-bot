# How much of our coins' lead was visible at the time? (2026-12-24, 14:50 Paris; asked by the study session)
**Question:** a coin of ours brings the bot more than a coin taken by rule (since 2025: 15 euros against -3 for 1,000 a year). How much of it comes with what could be read at the time (length of history, money traded), and how much is left for "picked in 2026 among living coins"?
A fact only: no rule, no filter, no list comes from it. 2022-01 to 2026-08-31 is observed, each year apart; it proves nothing alone.

## Rules, written before any gain is read
- **The bot:** the daily strategies the replay held in each window, with their weights, unchanged.
- **Three groups, each quarter:** OURS (the 25, once their perpetual is 90 days old and still traded); BY RULE: the 60 most traded that are not ours; ALIKE: for each of ours, the 3 nearest coins of the time that are not ours.
- **Nearest** (`match.py`, reads no price change): money traded in the quarter before within a factor of 2, and days since the first price within a factor of 2 (3 years and more count as 3 years); the smallest sum of the two squared log distances. Coins that died later are in, with their loss. A coin of ours without any is counted, not matched.
  3 and not 5 for the time it takes: 5 would not be ready today.
- **Cost of trading cannot be matched on a measure:** no order book of the time exists for the other coins. Main line, the same scale for everyone, by place of money traded: 9.5 bps for the first 12, 15 to place 25, 20 to 60, 25 beyond; x 1.6 in 2022, x 1.4 in 2023; x 0.82. So at close money traded the cost a dollar is close by construction. Beside: ours at their own measured rates.
- **Unit:** 1,000 euros on one coin for a year; a coin-quarter is its gains over the quarter over the quarter's days; a coin that dies, or that no strategy can trade, leaves its money idle. No charge for entering or leaving a list, in any group (so the figures differ a little from `later/more/`).
- **The gap, cut in three that add up:** ours less by rule = (alike less by rule: **what was visible**) + (ours matched less alike: **what is left**) + (all ours less ours matched: the unmatched, BTC and ETH mostly).
- Prices alone and net; each year; 2022-24 and 2025-26; with and without ZEC. Also a dollar traded, dollars traded, Sharpe of each group at equal shares.
- **Error:** our coins drawn again, each with its quarters and its alike coins; and quarters drawn again; the larger of the two is given.
- **Reading:** "left" is told from 0 only at 2 errors or more. If not, the answer is its range.
- **Check before reading:** some coin-windows of ours are run again in the new set-up and must give the old days.
**Cannot be separated:** the strategies were tested on these 25 coins. What is left = the choice of living coins + the fit of the strategies to them + chance + whatever was visible and is not in the match (for instance how much a coin moves).
**Expected (guesses):** ours less by rule 15 to 20 euros in 2025-26, 30 to 40 in 2022-24. Visible: a quarter to a third of it (a long history helped in 2025). Left: about 10 in 2025-26 with an error of 7 or 8, so not told from 0; about 25 in 2022-24, told from 0. Without ZEC a few euros less.
**Order of the runs:** alike coins 2025-26, alike coins 2022-24, then the rest of the 60 for 2022-24. First reading by 18:00 Paris.
**Why this can't leak:** groups are made at each quarter's first day from the quarter before; strategies and weights were decided on the windows before; no price after 2026-08-31 (asserted).

# First part: 2025-01 to 2026-08 (15:45 Paris). 2022-24 is still running
1,000 euros on one coin for a year, daily strategies; in brackets one error. 153 of 175 coin-quarters of ours matched (without: BTC and ETH 7 each, DOGE and XRP 3, PEPE and SUI 1); 108 alike coins, 11 of them stopped inside a quarter; alike over ours: money 0.99, history 1.00.

| 2025-26 | Prices alone | Net, one cost scale | Prices alone, without ZEC | Net, without ZEC |
|---|---|---|---|---|
| Ours | 23.8 (12.3) | 6.7 (12.7) | 20.6 (13.8) | 3.1 (14.0) |
| By rule | 8.6 (9.3) | -2.3 (9.7) | 8.6 (9.3) | -2.3 (9.6) |
| **Gap** | **15.2 (6.6)** | **9.0 (7.0)** | 12.0 (6.0) | 5.5 (6.2) |
| of it visible at the time | 3.7 (5.9) | -0.1 (5.9) | 5.5 (5.8) | 1.9 (5.8) |
| **of it left** | **8.0 (9.9)** | **5.1 (10.0)** | 2.4 (10.4) | -1.3 (10.3) |
| of it unmatched (BTC, ETH mostly) | 3.5 (2.7) | 4.1 (3.0) | 4.1 (3.0) | 4.8 (3.3) |

- **Of the 17 euros of `later/more/`, about 8 are the cost rates, not the coins:** ours were charged their own measured rates (14.7 net), the others an assumed scale; on the same scale ours bring 6.7. Whether the others' true rates are as high as assumed is not known.
- **What is left is not told from 0** (0.5 to 0.8 error), and without ZEC there is nothing left net. An error of 10 also means it could be 20 or more.

# First reading, 2022-01 to 2026-08 (17:35 Paris)
**Missing:** the coins BY RULE of 2022-24 are not all run yet (106 coin-quarters count as idle). So "gap" and "visible" of 2022-24 are not given here; what is LEFT does not use them and is complete.
**Against coins of the same history and the same money traded, ours brought 25 euros more in 2022-24 (error 9) and 8 more in 2025-26 (10), before costs. The first is told from 0, the second is not. It comes with the coins' own prices: ours rose 16 % more a quarter than their alike coins, which nobody could know.**

| 1,000 euros on one coin for a year (matched coins; one error) | Ours, prices alone | Alike | **LEFT, prices alone** | **LEFT, net, one cost scale** | LEFT, net, without ZEC |
|---|---|---|---|---|---|
| **2022-24** | 58 (16) | 33 (10) | **25 (9)** | **21 (9)** | 22 (10) |
| **2025-26** | 20 (11) | 12 (12) | **8 (10)** | **5 (10)** | -1 (10) |
| 2022 | 44 | 35 | 9 (7) | 7 (7) | 6 (7) |
| 2023 | 57 | 40 | 17 (11) | 12 (11) | 15 (11) |
| 2024 | 71 | 25 | 46 (18) | 41 (17) | 41 (20) |
| 2025 | 16 | 11 | 6 (9) | 4 (9) | -4 (9) |
| 2026, to August | 26 | 15 | 11 (22) | 7 (22) | 2 (22) |
| All | 44 (12) | 25 (8) | 19 (7) | 15 (7) | 13 (8) |

| Sharpe, equal shares, net, one cost scale, daily strategies | 2022-24 | 2025-26 | All |
|---|---|---|---|
| Ours, matched | 1.41 | 0.14 | 1.02 |
| Alike | 0.68 | -0.14 | 0.42 |
| Difference (error) | 0.75 (0.25) | 0.40 (0.51) | 0.70 (0.22) |

Matched: 384 of 432 coin-quarters (without: BTC and ETH 19 each, PEPE, DOGE, XRP 3 each, SUI 1). 171 alike coins, 19 stopped inside a quarter (some died, some were swapped for a new coin). Money traded, alike over ours: 0.99; history: 1.00. A dollar traded before costs, 2022-24: 55 bps x 2.9 % a day on ours, 36 x 2.5 % on the alike.

## Why (`why.py`; looked for after the result)
| | Ours, price in a quarter | Alike | Difference (error over coins) | LEFT, prices alone | LEFT if both had moved the same (error) |
|---|---|---|---|---|---|
| 2022-24 | +16 % | 0 % | **16 (10)** | 25 | **14 (4)** |
| 2025-26 | -4 % | -16 % | **12 (6)** | 8 | **1 (5)** |

- **The bot follows a coin's own rise, and ours rose more than coins that looked the same at the time.** Where our coin did better than its alike coins: +81 euros left; about the same: +9; worse: -18 (2022-24).
- About 11 of the 25 euros go with that higher rise; 14 remain when both moved the same. This last part is where the fit of the strategies to our coins would sit; it is not proof of it, and the line drawn through the cases is rough.
- **Not one or two coins in 2022-24:** 20 of 23 bring more than their alike coins, and without the three largest 20 of the 25 remain. 2024 makes most of it. In 2025-26 it is ZEC (6 of the 8): 14 of 23, and -2 without the three largest.
- Ours do not move more than the alike coins (90 % a year against 99): agitation is not the reason.

## What cannot be separated
- What is left holds together: the choice in 2026 of coins still alive and risen; the fit of strategies tested on these 25 coins; whatever was visible and is not in the match; chance.
- **So, on 2022-24 and for the daily strategies, a coin of the same look brought about 0.4 of what ours brought net (15 against 36), and 0.6 before costs.** 21 euros of 36 is the most that choice and fit together can have added there, to one error of 9.

## Does it agree with the Sharpe of 1.6 instead of 2.0 (`moving/`, 2022-24)?
Yes in direction, and it says more, for a reason: list (a) there still held 125 seats of ours in 300, so 1.60 is not free of the choice. Its others alone: 1.18 against 1.91 for ours; the daily strategies alone 0.89 against 1.43. Here 0.68 against 1.41. Per dollar before costs: 0.72 there, 0.66 here. Different too: coins of the same size as ours here, the largest there; costs by place here.

**Checks.** Set-up run again on days already known, both periods: 10,137 coin-days, no difference. "Prices alone" made again by other code: 25.1 and 8.0, the same. 8,790 coin-windows asked, none failed.
**Against what I expected.** Right: about 25 left in 2022-24, told from 0; 2025-26 not told from 0. Not expected: 2024 alone makes most of it, and nothing is left without ZEC since 2025.
