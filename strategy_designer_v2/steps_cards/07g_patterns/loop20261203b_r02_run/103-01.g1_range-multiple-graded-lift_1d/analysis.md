---
line: 7.g patterns
backtest: 103-01.g1_range-multiple-graded-lift_1d
idea tested: 103-01.g1_range-multiple-graded-lift
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3726 USD
---
## Findings
- **F1:** In choppy calm bars on the non-overlapping grid, the day's range over the mean range of the 10 days before it (today left out) separates the next 10 days best: top third +1.15 % excess against bottom third −9.64 %, Welch t 3.27, Spearman 0.35 (p 0.012, 51 cases). Over 5 days the same measure gives t 2.67 and Spearman 0.30 (98 cases).
- **F2:** Taking today out of the base helps. Over 5 days the range over the past 20 days excluding today gives t 2.57 (+2.00 % against −3.33 %, 88 cases). The plan's base, which includes today, gives t 2.01. The step-5 forecast, which standardises that ratio over 60 values, gave only t 1.36 on all windows, so the grading is diluted by the standardisation and the 20-day base.
- **F3:** The day's range and where it closes in that range add up over the next 5 days (excess return, 88 cases):
- **F4:** The day's own return does not grade the next 5 days: tercile t 0.37, Spearman −0.03, 104 cases. Wide days beat narrow ones on both down days (+2.17 % vs −5.72 %) and up days (+1.13 % vs −1.34 %). So the effect is the width, not the day's direction.
- **F5:** The width effect varies by window. Wide minus narrow is positive in w11, w12, w13, w14 and w18 and negative in w10 and w15, on few cases per window. The book's gains are concentrated: its best 10 % of days sum to 5.4 times its total net. BCH and XMR lose (−0.19 % and −0.24 % a day in a position) while XRP and ZEC gain (+0.45 % and +0.51 %).

## Ideas
- `103-01.g1.g1_prior-range-multiple-ten-day-lift` (from F1, F2, F4): In a choppy, calm market, the larger a day's high-to-low range as a multiple of the coin's average daily range over the 10 days before it, the larger the coin's rise over the next 10 days.
- `103-01.g1.g2_wide-day-high-close-lift` (from F3, F2): In a choppy, calm market, the wider a day's high-to-low range against the coin's average range of the past 20 days, and the nearer its close sits to the day's high, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
