---
line: 7.c no effect
backtest: 133-01.c2_calm-broad-week-falls-extend_1d
idea tested: 133-01.c2_calm-broad-week-falls-extend
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5922 USD
---
## Findings
- **F1:** In calm markets, the tested situation shows no continuation: a 5-day fall that most other coins shared gives a mean excess 10-day return of -0.79 % (t -0.18, 39 cases on 11 days); the verdict's own measure is +0.33 % (t 0.35, 272 days), against a 0.33 % trade cost.
- **F2:** The grading the idea claims is not there: calm falls with 50–75 % of the other coins down are followed by +8.1 % excess over 10 days (t 1.88, 6 days), but 75–90 % by -10.1 % (t -1.53, 3 days) and 90–100 % by -3.3 % (t -0.27, 2 days), so the effect does not grow with the share.
- **F3:** Broad falls also do not reverse as the brief claimed: across all regimes, a fall shared by more than two thirds of the other coins carries on by -0.48 % over 10 days (t -0.16, 83 cases on 24 days) and by +1.28 % over 5 days (t 0.79, 40 days); both are near zero.
- **F4:** Broad rises carry on rather than reverse: across all regimes, a 5-day rise shared by more than two thirds of the other coins is followed by +5.15 % more than the coin's drift over the next 10 days (t 2.14, 63 cases on 19 days), +1.02 % over 5 days (t 0.71) and +0.42 % over 3 days (t 0.52).
- **F5:** A coin's 5-day move against the other coins' median reverses over the next 10 days in agitated markets, by -4.74 % per case (t -2.53, 101 cases on 36 days); the same reading is -0.42 % in calm markets (t -0.35, 26 days).
- **F6:** That relative reversal is present at every size of the coin's gap from the others over 10 days, at -2.04 %, -2.89 % and -2.13 % from the smallest to the largest third (t -1.27, -1.65, -0.88), so it is not clearly graded by the gap's size.
- **F7:** Moves made alone are too rare to judge: only 6 lone 10-day fall cases (+13.6 %, t 3.58) and 19 lone rise cases (-1.68 %, t -0.63), with no consistent sign between the two sides.

## Ideas
- `133-01.c2.c1_broad-week-rises-extend` (from F4, F3): When a coin has risen over the last 5 days while most of the run's coins rose with it, it keeps rising over the next 10 days, and the further rise is larger the larger the share of coins that rose alongside it.
- `133-01.c2.c2_agitated-relative-moves-revert` (from F5, F6): In an agitated market, when a coin's 5-day return has run ahead of or behind the median 5-day return of the run's other coins, it moves back toward them over the next 10 days, and the move back is larger the larger the gap.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
