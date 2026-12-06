---
line: 7.g patterns
backtest: 104-01_wide-three-day-range-rise_1d
idea tested: 104-01_wide-three-day-range-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3296 USD
---
## Findings
- **F1:** The idea's own measure shows no graded effect in rising agitated markets on the explore half. On 101 regime cases on a 5-day grid, the 3-day range over the 20-day mean daily range has a Spearman of 0.16 with the excess 5-day return, but its terciles run +2.9 %, -2.6 %, +3.6 % (top minus bottom Welch t 0.17).
- **F2:** The multi-day range adds nothing at any horizon. Top minus bottom tercile t is 0.17, 1.08, 0.11, 0.17 and -0.02 at 1, 2, 3, 5 and 10 days.
- **F3:** The single-day range is no better than the 3-day one. Its terciles give t -0.18 at 5 days.
- **F4:** The regime's cases carry no unusual move on average: a mean excess 5-day return of +0.25 % (t 0.18, 115 cases).
- **F5:** These cases are concentrated in a few places:
- **F6:** The strongest pattern seen is nearness to the 20-day high. Coins closer to it rose more over 5 days: top minus bottom tercile +5.1 % against -4.1 %, Welch t 2.39, 101 cases. The 10-day high gives t 2.38 (109 cases), and the 10-day horizon gives t 2.00 (50 cases).
- **F7:** These results came from about 30 tests (13 measures and 5 horizons), so F6 does not clearly stand out from chance. It also flips by coin: ETH's near-high half earned less (+0.6 % against +2.1 %). And "nearness to high rises" in rising markets is already held on the regime map (034-01, 034-01.b1, 034-01.e1).
- **F8:** Lower 20-day volatility came before larger 10-day excess returns (t -2.41, 50 cases). The sign is weak at shorter horizons (t -0.63, -0.63, -0.53 at 1, 2, 3 days), so with this many tests it is not a pattern I can separate from chance.

## Ideas
- No ideas: Over 13 measures, 5 horizons, coins, windows and weekdays, the multi-day range shows no graded effect. The only pattern near t 2.4 (nearness to the 20-day high) is not clear of chance given the number of tests, flips on ETH, and is already held on the regime map for rising markets.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
