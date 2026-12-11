---
line: 7.b inconclusive
backtest: 126-02_calm-uptrend-quiet-run-fade_1d
idea tested: 126-02_calm-uptrend-quiet-run-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5455 USD
---
## Findings
- **F1:** The tested grading is not in the data. The excess 2-day fall does not grow with the count of quiet days: Spearman of run length against the excess fall is 0.044 (p 0.48) among the cases, the step-5 slope is -0.00082, and by run length the mean excess fall goes +0.02 % (2 days, t 0.03), +0.30 % (3 days, t 0.20), +1.60 % (4–5 days, t 1.70), -0.16 % (6–8 days, t -0.17), +1.01 % (9+ days, t 1.20). The verdict's positive mean (+0.60 %, t 2.10, 457 days) therefore cannot pass the slope check.
- **F2:** How thin the volume has been does grade the fall. Thinness is the 5-day mean of log(volume / 20-day average volume), and the slope of the excess fall on it, over all rising-calm grid bars, is +0.023 at 2 days (t 2.93, n 579), +0.043 at 3 days (t 4.11, n 571) and +0.057 at 5 days (t 3.83, n 555). The 3-day version gives the same at 3 days (t 3.87). The 7-day version is weaker at 2 days (t 2.07).
- **F3:** The grading holds inside the thin side alone (5-day mean ratio below average). The slope is t 1.94 at 2 days, t 2.65 at 3 days and t 2.77 at 5 days, on about 370 cases. So it is not only heavy-volume days being followed by rises.
- **F4:** Part of the slope comes from the heavy-volume end. The thin side's mean excess fall is small: +0.38 % at 2 days (t 0.92, 231 days). After heavy-volume stretches the coin rises more than its drift: -0.83 % at 2 days (t -1.34) and -1.74 % at 3 days (t -2.03, 150 days). The top thin3 quintile shows the same rise, -1.36 % at 2 days.
- **F5:** The effect is uneven across years and coins, so this data shows it only faintly.
- **F6:** The idea shows more at 3 to 5 days than at the plan's 2 days.

## Ideas
- `126-02.b1_calm-uptrend-thin-week-fade` (from F1, F2, F3, F6): In a rising, calm market, the lighter a coin's volume has been over the last 5 days against its own 20-day average volume, the larger its fall over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
