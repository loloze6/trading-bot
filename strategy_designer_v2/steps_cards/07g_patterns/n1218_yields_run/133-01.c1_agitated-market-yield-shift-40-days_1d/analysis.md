---
line: 7.g patterns
backtest: 133-01.c1_agitated-market-yield-shift-40-days_1d
idea tested: 133-01.c1_agitated-market-yield-shift-40-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4056 USD
---
## Findings
- **F1:** The tested 2-year yield signal shows its strongest reading at 5 days, not 40. Graded −z × excess over all regimes has t 1.68 (116 days, Spearman rho −0.17), and in the agitated regime t 1.88 (80 days). At 10 days it fades to t 0.35 (56 days) and at 20 days to t 0.93 (26 days). None reaches 2.
- **F2:** The 10-year yield's 20-day change, used as a sign bet in the falling trend over 5 days, has mean +3.0 % excess per case with t 2.59 (62 days), and it is positive in each of 2018 to 2021 (+2.2 %, +2.7 %, +3.9 %, +5.1 %). Graded, the same bet has t only 1.93. It is the best of about 120 regime × signal × horizon cells, so it is within what chance alone would produce.
- **F3:** At 20 days, the 2-year z quintiles do not order the excess return monotonically (+19.8 %, +1.3 %, −3.7 %, +1.3 %, +5.3 % from the lowest to the highest z). Only the lowest quintile stands out, with t 1.62 on 5 days.
- **F4:** The coin's own past 20-day return does not predict its next 10, 20 or 40 days in any regime: Spearman p ≥ 0.06 in all 14 cells, and the only near-miss is choppy at 40 days (rho −0.41, 21 cases). Its own 20-day volatility tercile does not either (10-day excess +0.8 %, +1.1 %, +0.2 %).
- **F5:** The book loses mainly in the rising trend (mean daily −0.057 % over 2,880 coin-days, against +0.053 % choppy and +0.056 % falling) and in its first windows (w5 −0.49 %, w6 −0.99 % a day). That is a few early periods, not a steady drag.
- **F6:** Coin daily returns are highest on Friday (+0.67 %, t 3.39) and Saturday (+0.70 %, t 4.00, about 860 coin-days each). This t counts coin-days that share the same day, so it is overstated. It also repeats the late-week gain the map already holds (045-01) among the many always-on long books.

## Ideas
- No ideas: I looked at the 2-year and 10-year yield changes and the curve change at 5 to 40 days by trend and agitation, the coin's past return, its volatility level, weekdays, and the book by regime and window. No new pattern stood out from chance once the number of angles is counted: the best yield readings reach t 1.7 to 2.6 among about 120 cells. The only strong-looking pattern, the late-week gain, is already held.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
