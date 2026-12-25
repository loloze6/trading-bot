# What is left when the money traded over the year before is close too (2026-12-24, 17:45 Paris; the study session's request, after the checker's part 19)
**Expected, before the run:** 2022-24 falls from 21 to about 12 net (error 10 or 11), not told from 0; before costs about 15. 2025-26: 0 to 5, not told from 0. The missing coins, smaller or falling, change the checker's 11 to 15 by a few euros either way.

**Why:** the match of `RUN.md` looked at the money of ONE quarter. A coin just risen to that size and one that had it for years looked the same. The checker found, after seeing the gap, that with a longer look 2022-24 falls to 11 to 15 net; but only 73 of 100 of those nearest coins had been run.
## Rules, written before the run
- **Alike:** days since the first price within a factor of 2 (3 years and more count as 3), money traded within a factor of 2 over the quarter before AND over the 12 months before (days before the listing count as nothing traded); the 3 nearest by the sum of the three squared log distances; delisted coins in, ours never.
- **One neighbour:** 24 months in place of 12. No other version is read.
- All the rest as in `RUN.md`: strategies, weights, one cost scale, coin-quarters, idle money, 1,000 euros a year.
- **Error, the checker's:** coins and quarters drawn again together, 1,000 times.
- **Read once,** when every coin is run: each year, 2022-24, 2025-26, all; prices alone and net; with and without ZEC; coin-quarters of ours without a match counted. Beside it, the first match on the SAME coin-quarters of ours, so that a change is the match's and not the coins'.
- **Reading:** told from 0 at 2 errors. At 2022-24 net: 2 errors or more = the choice and the fit are shown; less = not shown, given as a range.
**It cannot separate** choice, fit and chance; and it was thought of after the gap was seen, so it can weaken the first figure, not replace it as a proof.
**Why this can't leak:** `match_long.py` reads only days before each quarter, no price change; prices end at 2024-12-31 or 2026-08-31 (asserted).

## Result (06:55 Paris, 2026-12-25; read once)
**Complete:** 27,862 coin-windows asked for, 1,190 without a row, each with a reason of the engine's own rule, none without (`../two/complete.py long`); nothing failed. 371 of our 432 coin-quarters have an alike coin; 61 have none (BTC 19, ETH 19, XRP 7, PEPE 6, DOGE 4, others 6).
**LEFT = ours less alike, net euros a year on 1,000 euros given to one coin (error, coins and quarters together):**

| | 2022-24 | 2025-26 | 2022 | 2023 | 2024 | 2025 | 2026 | all |
|---|---|---|---|---|---|---|---|---|
| ours / alike, 12 months | 37 / 20 | 0 / -1 | 25 / 19 | 31 / 20 | 52 / 20 | -1 / -5 | 2 / 3 | 23 / 12 |
| **LEFT, money close over 12 months too** | **17 (10)** | **2 (15)** | 6 (12) | 11 (15) | 32 (17) | 4 (16) | -1 (29) | 11 (8) |
| LEFT, the first match, same coin-quarters | 22 (12) | 2 (14) | 8 (13) | 14 (17) | 42 (22) | 3 (15) | 1 (26) | 15 (9) |
| LEFT, the neighbour, 24 months | 9 (10) | -4 (14) | 2 (12) | 2 (14) | 20 (20) | 1 (15) | -12 (24) | 4 (8) |
| LEFT before costs, 12 months | 20 (10) | 4 (15) | 7 (12) | 13 (15) | 36 (18) | 6 (16) | 0 (29) | 14 (8) |
| LEFT without ZEC, 12 months | 18 (10) | -4 (14) | 6 (13) | 15 (16) | 31 (19) | -2 (13) | -6 (28) | 10 (9) |

- **By the rule: 2022-24 is 1.8 errors, under 2: the choice and the fit of our coins are NOT SHOWN once the year's money is close too.** The range: 9 to 22, by how long one looks back at the money. Before costs it is 2.05 errors: at the line, no more; the rule was on the net figure.
- **By the length of the look, 22, 17, 9: three figures inside one error of each other. A direction, not a finding.**
- **Most of what is left is 2024 (32); 2025-26: nothing seen** (2, error 15: it could hide a gap of 30 either way).
- On these coins the strategies also gained on the alike ones: 20 net in 2022-24, a little over half of ours. In 2025-26 neither gains after this cost scale (0 and -1).
**Expected:** about 12 (10 or 11) in 2022-24, 15 before costs, 0 to 5 in 2025-26. Found 17 (10), 20, 2: higher than guessed, same reading.
**Checked:** made again by other code from the day files (`again_long.py`): 17.1, 1.9, 8.8, -4.0, the same. Same coins run twice in the new folder: identical days (5,427 coin-days).
**Limits:** thought of after the first gap was seen; daily strategies only; one cost scale, the alike coins' own costs are not measured; BTC, ETH and XRP have hardly any alike coin, so this says little of them; "not shown" is not "nothing": a true gap of 15 a year could not be told from 0 here.

| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| F16, settled: with the year's money close too, our coins' advantage over alike ones is not told from 0 | 17 (10) net in 2022-24, 9 to 22 by the length of the look; 2 (15) in 2025-26 | 25 coins, 371 coin-quarters, daily strategies | not known: 22, 17, 9 by the length of the look are inside one error of each other | 2024 makes most of it (32); BTC, ETH, XRP hardly matched | our past level is to be read as flattered by an unknown amount, somewhere from 0 to over 20 euros of 37 in 2022-24 | `later/choice/LONG.md` |

**For the checker:** `all_coins_long.csv.gz` (day by coin) and `all_coins_long_quarters.csv.gz` (every coin-quarter of ours and of both longer matches; `new` = not in the first file), from `all_coins.py long`. The four main figures come back from the quarter file: 17.1, 1.9, 8.8, -4.0.
