---
line: 7.c no effect
backtest: 123-02.b1_calm-bear-weakness-continues_1d
idea tested: 123-02.b1_calm-bear-weakness-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4486 USD
---
## Findings
- **F1:** Inside falling calm, weak coins (20-day return below 0) did fall more than their normal drift on the non-overlapping grid, by -2.1 % over 5 days (210 cases, t -2.01), -4.2 % over 10 days (103 cases, t -2.27) and -9.8 % over 20 days (53 cases, t -2.80). The continuation the brief describes is therefore present in the regime.
- **F2:** That continuation is not graded by the depth of the 20-day drop, which is why the tested slope failed (step 5: t +0.78, 420 cases). The deepest drop quartile fell least, -2.7 % over 10 days (t -0.63) and -6.4 % over 20 days, against -6.8 % (t -2.88) and -16.8 % (t -5.68) for the second quartile. The OLS slope of the 10-day excess return on the 20-day return was 0.039 (t 0.63, 163 cases), and every falling-calm quintile of the 20-day return, including the rising ones, showed an excess of -2.6 % to -5.7 %.
- **F3:** Among weak coins in falling calm, the fall shrinks as the largest volume-times-range day of the past 20 days grows, as the brief's climax reasoning predicts. Over 10 days the excess is -7.2 % (t -2.24, 33 cases) in the lowest climax tercile, -3.7 % (t -1.60) in the middle and -1.4 % (t -0.39) in the highest. Over 20 days it is -12.4 % (t -2.48, 16 cases), -11.5 % (t -2.02) and -2.7 % (t -0.37). The linear slope on the log of the climax measure is weak, at t 0.94 over 10 days and t 1.03 over 20 days (98 and 48 cases).
- **F4:** The deepest-climax coins also had the deepest drops (mean 20-day return -20.6 % in the top climax tercile against -11.4 % in the bottom). The deepest drops therefore tend to be the coins that have already capitulated, which reverses the grading the tested idea assumed.
- **F5:** The falling-calm effect comes from 2018 and 2019 (windows w8, w9 and w12: excess -5.9 %, -6.3 % and -5.7 % over 10 days, with 27, 23 and 29 cases). w10 and w18 are near 0 (-0.5 % and -0.3 %), and w1, w3 and w14 are positive on 1 to 3 cases. This concentration is the brief's own warning about a single falling episode.
- **F6:** In falling agitated, weak coins rose instead, by +4.7 % excess over 10 days (40 cases, t 0.82). The deepest drop quartile rebounded +21.6 % over 10 days (10 cases, t 1.72), and the slope on the 20-day return was -0.14 (t -1.52). This side is long and off the brief's short-only book.
- **F7:** The size makes the tested book unpayable. The unusual move is +0.33 % per case over 10 days (t 0.37, strength 0.023) against a trade cost of 0.26 %, while the regime's own excess fall in F1 is about 16 times that cost.

## Ideas
- `123-02.b1.c1_no-climax-weakness-continues` (from F1, F2, F3, F4, F5, F7): In a calm falling market, a coin down over its past 20 days falls further over the next 20 days the smaller its heaviest day of those 20 days was, a day's volume against its usual volume times its range against its usual range; the bigger that day, the less of the fall remains.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
