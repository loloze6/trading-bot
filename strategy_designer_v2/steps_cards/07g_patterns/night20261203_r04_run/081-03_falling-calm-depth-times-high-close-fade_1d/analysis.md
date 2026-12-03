---
line: 7.g patterns
backtest: 081-03_falling-calm-depth-times-high-close-fade_1d
idea tested: 081-03_falling-calm-depth-times-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3948 USD
---
## Findings
- **F1:** Across the 928 falling-calm coin-days in the explore half, the next day fell 20 bps more than the coin's normal drift (t -1.49), and the sign was not stable by year: -69 bps in 2018 (414 days) and -42 bps in 2019 (223), but +96 bps in 2020 (157) and +50 bps in 2021 (77).
- **F2:** The tested situation, closeness of the close to the day's high, did not grade the next day: by close-location quintile the unusual next-day move was +13, +1, -56, -12 and -47 bps (best t -1.95), with no steady rise in the fall from the low quintile to the high one.
- **F3:** The 60-day decline that the idea multiplies in did not grade the next day either: by r60 quintile the move was -5 bps for the deepest falls (mean -45 %), then -46, -49, -58 and -14 bps (all |t| < 1.5), so a deeper decline did not bring a larger fall.
- **F4:** The strongest graded pattern was continuation of the 5-day move over 3 days: the lowest r5 tercile fell 177 bps more than drift (t -2.08, 98 cases), against -3 bps in the highest; but the graded slope on non-overlapping 3-day cells has a t of only -1.55 (r5) and -1.69 (r5z, 262 cases on 142 days), and at 1 day only -0.92.
- **F5:** That continuation is not robust by coin or year: on the 1-day horizon the low-minus-high r5z gap points to continuation for BTC (-52 vs 0 bps), LTC (-75 vs -24) and XMR (-47 vs +9), the other way for ADA (+293 vs +70), and the other way in 2016 and 2021 (2016: +47 low vs -100 high).
- **F6:** The other angles gave isolated cells with no grading, the size expected by chance from about 60 cells looked at: range-relative quintile 2 at -107 bps (t -3.47) between neighbours at -14 and -10, Sunday at -84 bps (t -2.06), and a 20-day-high distance quintile at -79 bps (t -2.22).
- **F7:** The book's 518 active days averaged -2.9 bps a day, with the worst 5 % of days carrying -29 % of the absolute daily moves against +22 % for the best 5 %, so no small group of days carries a hidden gain.

## Ideas
- No ideas: Over about sixty cells looked at in falling calm markets (forecast inputs, 1-, 5-, 20- and 60-day returns, range, volume, weekday, coin, year, 1- and 3-day horizons, and the book's best and worst days), no pattern stood out from chance: the best graded slope, a 5-day fall continuing over 3 days, has t -1.69 and flips sign across coins and years (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
