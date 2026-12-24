# What is left when the money traded over the year before is close too (2026-12-24, 17:55 Paris; the study session's request, after the checker's part 19)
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
