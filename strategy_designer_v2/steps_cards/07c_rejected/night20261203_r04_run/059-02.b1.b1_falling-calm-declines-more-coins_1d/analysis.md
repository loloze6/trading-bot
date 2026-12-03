---
line: 7.c no effect
backtest: 059-02.b1.b1_falling-calm-declines-more-coins_1d
idea tested: 059-02.b1.b1_falling-calm-declines-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4061 USD
---
## Findings
- **F1:** In falling calm markets the coin fell more than its normal drift at every horizon, whatever the depth. On the explore windows' non-overlapping grid the mean excess return was −0.34 % over 1 day (t −2.28, 740 cases), −1.09 % over 3 days (t −2.63, 243 cases) and −1.77 % over 5 days (t −2.38, 143 cases). The regime itself carries the fall, which the plan's level-weighted short measure could not separate from grading, because 91–95 % of cases had a negative depth.
- **F2:** The depth below the 14-day high grades the fall only weakly. Its Spearman correlation with the excess return was 0.137 over 3 days (p 0.03) but 0.106 over 5 days (p 0.21), 0.189 over 10 days (p 0.11) and −0.07 over 20 days. The depth-weighted short gain had a day-clustered t of 1.84 over 3 days (132 days) and 1.61 over 5 days (79 days).
- **F3:** Over 3 days the depth terciles fall in order. The deepest third averaged −2.31 % excess (t −1.92, 48 days), the middle third −1.49 % (t −2.01) and the shallowest third +0.52 % (t 0.75). The 5-day terciles are much flatter: −2.26 % (t −1.04), −1.96 %, −1.09 %.
- **F4:** The swing-scaled return of the last 3 days grades the next fall better than the 14-day depth. Its Spearman correlation with the excess return was 0.153 over 3 days (p 0.017), 0.226 over 5 days (p 0.007) and 0.439 over 20 days (p 0.011, 33 cases). Its weighted short gain had a t of 2.05 over 5 days (79 days). Its most-down third averaged −3.89 % excess over the next 5 days (t −2.11), against −1.22 % and −0.19 % for the other two thirds.
- **F5:** The last-3-day grading points the same way on most coins and windows. Over 3 days rho was positive on BTC 0.096, LTC 0.126, XMR 0.304 and XRP 0.391; ADA was −0.143, but on only 6 cases. Rho was also positive in 5 of the 7 windows with at least 7 cases (w8 0.106, w9 0.054, w12 0.103, w14 0.162, w18 0.143) and slightly negative in w3 (−0.054) and w10 (−0.036).
- **F6:** The continuation is period-dependent. The 5-day excess was −3.74 % in 2018 (68 cases) and −1.93 % in 2019 (39 cases), but +4.20 % in 2020 and +2.28 % in 2021 (12–13 cases each). The book's +3.3 % a year and Calmar of 0.05 come with that unevenness.

## Ideas
- `059-02.b1.b1.c1_falling-calm-depth-3-day-horizon` (from F2, F3, F1): In a falling, calm market, the further a coin's close sits below its highest close of the past 14 days, measured in units of its own 30-day daily swing, the larger its fall over the next 3 days.
- `059-02.b1.b1.c2_falling-calm-recent-slide-continues` (from F4, F5, F1): In a falling, calm market, the steeper a coin's fall over the past 3 days, measured in units of its own 30-day daily swing, the larger its further fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
