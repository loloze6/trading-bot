---
line: 7.e profitable but not proven
backtest: 103-03.b1.e2.e1_raw-stretch-age-five-days_1d
idea tested: 103-03.b1.e2.e1_raw-stretch-age-five-days
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4321 USD
---
## Findings
- **F1:** Over the explored windows the book's mean gain in the regime is 43.8 bps per coin-day (t 3.29, 406 coin-days, mean position 0.66), and only 17.6 bps of it is the coin's own drift; the remaining ~26 bps is timing.
- **F2:** In the explored windows the gain is graded by the stretch's true age, counted from the record's regime columns. The mean gain per coin-day is -8.4 bps at ages 1-10 days (105 days), +15.0 bps at 11-20 (99), +53.1 bps at 21-40 (151) and +173.0 bps at 41-60 (50). The coin's 5-day return over those bands is -0.46 %, +0.67 %, +4.63 % and +8.08 %, and its 10-day return is -0.65 %, +2.32 %, +10.26 % and +11.83 %.
- **F3:** On the non-overlapping grid, the excess return's slope on true age has t 2.33 over 5 days (79 cases, 42 days) and t 3.12 over 10 days (39 cases, 21 days). The same slope on the recorded component age has only t 1.68 and t 1.75.
- **F4:** The recorded age the test regressed on equals the true regime age on only 89 % of in-regime bars (correlation 0.79, mean excess +3.8 days, maximum 75 against 61), so the plan measured a noisier age than the book's regime.
- **F5:** The 5-day excess return sorted by age band is -1.4 % (21 cases), -0.5 % (20), +4.7 % (28, t 2.33) and +6.7 % (10, t 2.11). Young stretches trail drift in w10, w14 and w17, and older ones lead in w10, w13 and w17.
- **F6:** The gain is concentrated. The top 20 coin-days give 1.50 of the 1.78 total, and the rest average 7.3 bps. Window w17 (2021) gives 0.95, BTC and LTC give 1.42, and 36 trades lasting 32 days on average win 92 % of the time, with the top 10 trades giving 434 of 798 points.
- **F7:** Inside the regime, quieter recent swings earn more. By quartile of 20-day daily volatility, mean gain is 109, 80, -5 and 33 bps a day, and the coin's 10-day return is +11.7 %, +11.7 %, +4.7 % and -0.6 % (about 89 days each). The grid slope of 5-day excess return on 20-day volatility has t -1.36.
- **F8:** Depth does not grade the move. The deepest quartile of the fall from the 60-day high (-68 % to -44 %) gives a 5-day return of -0.27 % and 13 bps a day, against +4.3 % to +6.2 % in the other quartiles. The grid slopes on depth (t 1.30) and on days since the 60-day low (t -0.33) are flat.

## Ideas
- `103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound` (from F2, F3, F4, F5, F8): In a falling, agitated market, a coin's rise over the next 10 days grows with the number of consecutive days it has been in its current falling, agitated stretch. It trails its normal drift in the stretch's first ten days and rises well above it after three weeks or more.
- `103-03.b1.e2.e1.e2_subsiding-swings-decline-rebound` (from F1, F7, F6): In a falling, agitated market, the quieter a coin's daily swings over its last 20 days, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
