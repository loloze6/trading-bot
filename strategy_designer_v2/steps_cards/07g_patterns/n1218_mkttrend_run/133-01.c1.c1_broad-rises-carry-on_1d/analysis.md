---
line: 7.g patterns
backtest: 133-01.c1.c1_broad-rises-carry-on_1d
idea tested: 133-01.c1.c1_broad-rises-carry-on
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4798 USD
---
## Findings
- **F1:** The brief's own effect is absent: on the 3-day grid, a coin's lag behind the other coins' 3-day move shows no graded catch-up. Over all moves, the mean excess return in the market's direction goes +0.65 %, +0.45 %, +0.97 %, +0.78 %, +0.74 % from the smallest-gap quintile to the largest (largest-gap t 1.36, 686 cases). On broad moves only, it is +0.50 % (t 0.58) in the least-lagging quintile against +0.17 % (t 0.29) in the most-lagging.
- **F2:** Inside a rising trend, the run's coins' 3-day market move scaled by its usual swing ranks the coin's next 3-day excess return: Spearman rho +0.140, p 0.000004, on 1085 non-overlapping cases. Over 5 days it is still rho +0.099, p 0.012, on 639 cases.
- **F3:** Inside a falling trend, the same scaled market move ranks the next 3-day excess return at rho +0.099 (p 0.002, 968 cases). Over 5 days it ranks it more strongly, at rho +0.131 (p 0.0016, 579 cases).
- **F4:** Inside a choppy trend, the relation turns the other way: rho -0.085 at 3 days (p 0.034, 616 cases) and -0.029 at 5 days (p 0.58). This dilutes the regime-blind test (step 5's unusual move -0.09 %, t -0.32).
- **F5:** Across all regimes, the scaled market move is not cleanly graded. Its 9th decile (median z 1.32) is followed by +4.2 % excess over 3 days (t 2.71, 52 days), but the top decile (median z 2.25) only by +1.5 % (t 1.16, 48 days). In the top decile, 2017 alone carries t 2.76 (9 days); the other years range from t 0.12 to t 0.86.
- **F6:** The book's gain rests on a few days. Its daily returns have a skew of 4.86 over 2174 days, and the top 1 % of days account for 98 % of the summed daily return, so the regime-blind book is barely more than holding (Sharpe minus holding's -0.014).
- **F7:** The total move per case, +0.34 %, is 1.0 times the 0.32 % cost of a trade. A larger move needs either the trend regimes where F2 and F3 show the grading, or a longer horizon (5 days in a falling trend).
- **F8:** A coin's own sharp one-day fall (lowest decile, z -1.53) is followed by +0.99 % excess the next day (t 2.37, 286 days), but the next decile has t 1.67. Among the many angles read, this does not stand out enough, and rebound ideas are already held in the falling agitated and choppy agitated cells, so no idea is written from it.

## Ideas
- `133-01.c1.c1.g1_rising-market-broad-move-carries` (from F2, F4, F7): In a rising market, the larger the run's coins' average 3-day move is against its usual 3-day swing, the further a coin moves the same way over the next 3 days: up after broad rises, down after broad falls.
- `133-01.c1.c1.g2_falling-market-broad-move-carries` (from F3, F4, F7): In a falling market, the larger the run's coins' average 3-day move is against its usual 3-day swing, the further a coin moves the same way over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
