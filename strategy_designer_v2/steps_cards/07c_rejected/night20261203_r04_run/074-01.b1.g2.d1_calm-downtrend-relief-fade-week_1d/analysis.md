---
line: 7.c no effect
backtest: 074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d
idea tested: 074-01.b1.g2.d1_calm-downtrend-relief-fade-week
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4223 USD
---
## Findings
- **F1:** The fall the idea claims is graded by the run's depth, even though its average is near zero: in falling calm markets, the slope of the short-signed unusual move on the run's fall measured in usual daily moves is positive at every horizon. The slope t is 4.03 at 1 day (250 cases), 5.49 at 3 days (85 non-overlapping cases), 3.79 at 5 days (48 cases) and 2.80 at 10 days (19 cases). These slopes are plain OLS, not clustered by day.
- **F2:** All run-ending up days taken together barely move. The short-signed unusual move is +0.60 % over 1 day (t 1.68 with the cases of one day together, 166 days), +1.43 % over 3 days (t 1.54, 58 days) and +1.84 % over 5 days (t 1.29, 30 days). The step-5 test found +0.08 % over 5 days (t 0.18, 986 cases), so the mean effect is weak.
- **F3:** The fall lives in the deepest runs. Runs in the top quartile of depth (4.5 usual moves on average) give a 3-day short-signed unusual move of +6.38 % (t 2.64, 14 cases on 11 days). The top half gives +3.68 % (t 2.19, 32 cases). The lowest quartile gives about 0 % at 1, 2 and 5 days.
- **F4:** Grading by the run's raw percent fall shows the same pattern. Runs of -11.5 % on average are followed by a short-signed unusual move of +1.71 % at 1 day, +2.14 % at 3 days and +2.05 % at 5 days. Runs of -0.7 % are followed by +0.01 %, +0.12 % and -0.24 % (63 cases per quartile).
- **F5:** The number of down days in the run does not grade the move the way depth does. Mean raw 5-day returns after the up day are +1.90 % for 1-day runs, -1.34 % for 2-day runs, +1.35 % for 3-day runs and -5.15 % for runs of 5 or more (13 cases). Cases with 3 or more down days have a 1-day unusual move of only +0.29 % (t 0.44).
- **F6:** The grading is not steady across periods. For the deepest quartile, the 1-day unusual short move is +3.4 % in w8 and +3.7 % in w9 but -1.2 % in w12 and w18. The 3-day move is +4.5 % in 2018 but -1.8 % in 2019 and -2.1 % in 2020. The check half must show the grading for the idea to hold.
- **F7:** The size of the up day itself does not grade the next move. Across up-day quartiles from +0.4 % to +6.8 %, the next day's raw return goes +0.79 %, -1.26 %, -0.33 %, -0.34 %, with no order.
- **F8:** The theory's contrast with rising markets is weak at the 1-day horizon. Run-ending up days have a next-day raw return of -0.29 % in falling calm and -0.46 % in rising calm. Over 1 day, the falling calm events trail the regime's other days (-0.29 % against +0.26 %, Welch t -1.69).

## Ideas
- `074-01.b1.g2.d1.c1_deep-slide-relief-fade-three-days` (from F1, F2, F3, F5, F6): In a falling, calm market, the first up day after a run of down days is followed by a fall in the coin's close over the next three days. The deeper the run's fall against the coin's usual daily swing over the last 30 days, the larger that three-day fall.
- `074-01.b1.g2.d1.c2_steep-slide-relief-fade` (from F3, F4, F6, F7): In a falling, calm market, the first up day after a run of down days is followed by a fall in the coin's close over the next three days. The larger the run's total percentage fall from its first down close to its last, the larger that three-day fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
