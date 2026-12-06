---
line: 7.c no effect
backtest: 107-02.e1.e1.e1_calm-swing-scaled-week-continues_1d
idea tested: 107-02.e1.e1.e1_calm-swing-scaled-week-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4092 USD
---
## Findings
- **F1:** In the explore half, the plan's own 10-day grid in rising calm shows the coins underperforming holding overall: 60 cases, mean excess over holding -1.19 % (t -0.45), and the same at 3, 5 and 20 days (-0.61 %, -0.33 %, -2.22 %). This matches the verdict, where the forecast > 0 cases averaged -1.54 % excess and the size measure gave an unusual move of -1.94 % per case (t -1.77, 172 days) against a normal drift of +1.44 %.
- **F2:** The raw scaled 5-day rise (5-day return over the 60-day daily standard deviation, not standardised, not clipped) does rank the next 10 days inside rising calm. On the plan's grid its Spearman correlation with the 10-day excess is 0.49 (p 0.001, 41 cases). Across all 10 grid offsets the mean correlation is 0.31, positive on every offset (range 0.15 to 0.49). The step-5 slope on the standardised, clipped forecast had only t 0.55 over 248 cases.
- **F3:** Most of the spread comes from the weak end and the very top, not from a graded middle. Pooled over the 10 grid offsets (descriptive, overlapping), the lowest quintile of the scaled 5-day rise (mean -2.5 units) is followed by -8.9 % excess over 10 days. The middle three quintiles sit at -2.7 % to -1.4 %, and the top quintile (mean +3.9 units) at +12.8 %. On the plan's own grid the bottom quintile is -11.4 % (t -4.78, 9 cases) and the top quintile +16.2 % (t 1.32, 8 cases).
- **F4:** The effect is stronger over a longer lookback and a longer horizon. The scaled 10-day rise has a mean Spearman correlation of 0.41 with the 10-day excess (all 10 offsets positive, range 0.12 to 0.62) and 0.52 with the 20-day excess (all 20 offsets positive, range 0.14 to 0.70). For the scaled 5-day rise the figures are 0.31 and 0.48. Pooled over offsets, the top quintile of the scaled 5-day rise is followed by +22.5 % excess over 20 days and the bottom quintile by -22.2 %.
- **F5:** The brief's own variable, the share of up days over 20 days, adds nothing.
- **F6:** The share of up days over the last 10 days does carry a positive signal. Its mean correlation is 0.19 with the 5-day excess (all 5 offsets positive), 0.27 with the 10-day excess (9 of 10 positive) and 0.33 with the 20-day excess (19 of 20 positive).
- **F7:** The positive tail rests mostly on one coin. Within each coin, top half minus bottom half of the scaled 5-day rise at 10 days is:

## Ideas
- `107-02.e1.e1.e1.c1_calm-two-week-scaled-rise-continues` (from F2, F3, F4, F7): In a rising, calm market, the larger a coin's rise over the last 10 days measured in units of its own usual daily swing over the past two months, the more it rises over the next 20 days.
- `107-02.e1.e1.e1.c2_calm-two-week-up-day-share-continues` (from F6, F5, F1): In a rising, calm market, the larger the share of up days in a coin's last 10 days, the more it rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
