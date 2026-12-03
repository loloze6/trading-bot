---
line: 7.c no effect
backtest: 103-02_wide-down-day-rise_1d
idea tested: 103-02_wide-down-day-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4331 USD
---
## Findings
- **F1:** The tested idea's own situation shows no reliable rise. Wide down days in choppy calm, read on the 5-day grid from each window's first bar, gave +2.34 % excess over 5 days (t 1.81, 27 cases). On the other four grid offsets the result swung between +3.76 % (t 1.18), -3.70 % (t -1.07), +2.66 % (t 0.81) and -0.59 % (t -0.32). The book's own entries split the same way by offset, from +2.17 % (t 1.56) to -3.94 % (t -1.09), which matches step 5's -0.02 % (t -0.02, 370 cases).
- **F2:** What the market did instead, inside choppy calm, was drift lower after narrow days rather than rise after wide days. On the offset-0 grid, narrow down days were followed by -5.59 % excess over 5 days (t -2.23, 26 cases) and narrow up days by -1.06 % (t -0.50). The two narrowest 20-day-range quartiles had -3.69 % (t -1.71) and -3.92 % (t -1.46), against +2.23 % and +1.31 % (t 1.41) for the two widest.
- **F3:** The gradient the brief describes is there across all days, whatever the day's direction, and it is steadier than the level. The slope of 5-day excess return on the log of the day's range over its 20-day mean was positive on all five grid offsets (0.057 t 2.88; 0.023 t 1.07; 0.013 t 0.58; 0.014 t 0.71; 0.001 t 0.04; about 85 cases each). Measured against the coin's 90-day swing, it was positive on all five offsets too (0.058 t 2.29; 0.046 t 1.59; 0.033 t 1.11; 0.045 t 1.48; 0.023 t 0.75).
- **F4:** The day's own move does not grade the next days. The slope of the excess return on the 1-day return was near zero at 5 days (-0.0075, t -0.04, 88 cases) and at 10 days (t -0.00). At 1 day the slope on the range ratio was positive (0.0066, t 2.32, 443 cases) while the slope on the day's return was not (t -1.49).
- **F5:** The effect does not hold everywhere.
- **F6:** The brief's down-close condition throws away half the graded signal, because the range grading works on up days as well as down days (F3, F4). The 5-day total move on the tested cases (+0.49 %) is only 1.4 times the 0.35 % cost of a trade, so a book on the down-only subset cannot pay.

## Ideas
- `103-02.c1_calm-chop-range-swing-rise` (from F2, F3, F4, F6): In a choppy, calm market, a day whose high-to-low range is wide against the coin's usual daily swing of the past 90 days, whether it closed up or down, is followed by a rise over the next 5 days, larger the wider the day is against that swing.
- `103-02.c2_wide-day-next-day-lift` (from F3, F4): In a choppy, calm market, a day whose high-to-low range is wide against the coin's average daily range of the past 20 days, whether it closed up or down, is followed by a rise over the next day, larger the wider the day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
