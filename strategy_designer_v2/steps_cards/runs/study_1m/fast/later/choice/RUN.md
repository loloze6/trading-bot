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
