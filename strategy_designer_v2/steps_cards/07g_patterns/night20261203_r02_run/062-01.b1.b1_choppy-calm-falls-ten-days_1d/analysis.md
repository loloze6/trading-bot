---
line: 7.g patterns
backtest: 062-01.b1.b1_choppy-calm-falls-ten-days_1d
idea tested: 062-01.b1.b1_choppy-calm-falls-ten-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3977 USD
---
## Findings
- **F1:** In choppy calm markets, the 20-day swing-scaled return grades the next 10 days far better than the tested 5-day one. Across all 10 offsets of the 10-day grid, the low half of the 20-day scaled return beat the high half on the short side in 10 of 10 offsets, by a mean of +6.8 % of excess return over 10 days. The Spearman correlation was negative in 9 of 10. For the 5-day scaled return the same split was positive in only 6 of 10, by a mean of +0.7 %, about 38 cases per offset.
- **F2:** On the main grid in choppy calm, a short 10-day excess return over holding rises by +3.4 % per standard deviation of the 20-day scaled fall (t 1.95, day-clustered, 41 cases on 28 days). The slope per standard deviation of the 5-day scaled fall is +2.0 % (t 0.77). The book's forecast tracks the 5-day measure (Spearman 0.92) much more than the 20-day one (0.55), so the book sized on the weaker grade.
- **F3:** On all choppy calm bars (overlapping, descriptive), the deepest third of 20-day scaled falls was followed by a short-side 10-day excess return of +8.7 % (125 bars). The middle third gave +0.6 % and the highest third +2.0 %. The deepest third was positive in every year shown (2016, 2018, 2019, 2020, 2021: +2.4 % to +32.3 %) and on every coin (ADA +7.4 %, BTC +7.6 %, LTC +9.4 %, XMR +11.4 %). Its size per case is many times the 0.34 % cost of a trade, where the tested idea's total move was only 0.5 times that cost.
- **F4:** Where the close sits in its 20-day range grades the same way in choppy calm. A close nearer the 20-day low was followed by a larger short-side 10-day excess: the Spearman correlation was negative in 10 of 10 grid offsets (mean −0.18), with the low half minus the high half at +6.7 % in 10 of 10. The clustered slope was +3.4 % per standard deviation (t 1.63, 41 cases).
- **F5:** On the choppy calm 10-day grid, a short position beat holding by a mean of +4.9 % per case (t 2.98 on 48 cases, not day-clustered). Six other angles showed no grade: one-day scaled move, close location in the day's range, day width, volume ratios, recent volatility change, and weekday. Their Spearman p values were 0.40 to 0.99, and the weekday t was below 2.2 on about 70 bars each.

## Ideas
- `062-01.b1.b1.g1_calm-choppy-month-fall-continues` (from F1, F2, F3, F5): In a choppy, calm market, a coin whose 20-day return is more negative, measured against its 30-day daily swing, falls further over the next 10 days. The larger the swing-scaled 20-day fall, the larger the further fall.
- `062-01.b1.b1.g2_calm-choppy-range-low-continues` (from F4, F1, F5): In a choppy, calm market, a coin whose close sits nearer the low of its last 20 days' range falls further over the next 10 days. The closer to that low, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
