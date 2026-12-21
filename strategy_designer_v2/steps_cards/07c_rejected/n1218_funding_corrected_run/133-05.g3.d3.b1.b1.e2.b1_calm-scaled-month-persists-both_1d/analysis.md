---
line: 7.c no effect
backtest: 133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both_1d
idea tested: 133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3969 USD
---
## Findings
- **F1:** The tested momentum effect is absent on the explore half. On the plan's 20-day non-overlapping grid in calm bars, the directional excess move (sign of the scaled return × the forward return minus the coin's drift) averages +3.9 % with t 1.70 (112 cases, 47 days), and its Spearman rank correlation with the scaled return is only 0.12. The full verdict gives t +0.13 over 560 cases, with an unusual move of -0.61 % (t -0.42) against a 0.32 % trade cost.
- **F2:** The two sides point opposite ways. After a sagging calm month (scaled return below 0), the coin ends 20 days later 10.5 % below its drift (t 3.09, 60 cases, 29 days). After a rising calm month it ends 3.7 % below its drift (t -0.86, 52 cases), so rises fade rather than persist and the two sides cancel in the book.
- **F3:** The fall side holds wherever the grid starts. On all 20 starting phases of the 20-day grid, the excess fall after a negative scaled month is positive (mean t 2.72, lowest 1.13, mean fall 10.7 %). On all 10 phases of a 10-day grid it is also positive (mean t 2.33, lowest 1.66, mean fall 4.6 %). On the rise side, every phase's t is negative (20-day mean t -1.01, 10-day mean t -0.57).
- **F4:** The fall side is not graded by how deep the sag was. Over 20 days, the small, middle and large thirds of the sag fall 13.7 %, 5.4 % and 12.3 % below drift (t 3.09, 1.12, 2.31). The rank correlation between the sag's size and the later excess fall is -0.06 over 20 days and 0.02 over 10 days.
- **F5:** Part of the fall side is calm-regime underperformance, not the sag. Every quintile of the calm 20-day scaled return ends below the coins' all-bar drift: -13.0 %, -6.1 %, -12.8 %, -4.1 % and -0.7 % from the lowest quintile to the highest.
- **F6:** The fall continuation lives only in calm. In agitated bars the same negative-scaled-month cases show no excess fall: -0.2 % over 5 days, -1.1 % over 10 days and -3.7 % over 20 days, with t between -0.16 and -0.44 (48 to 190 cases). Inside calm, the 20-day fall is strongest in falling trend (10.2 %, t 2.64) and choppy trend (14.1 %, t 2.04), and weak in rising trend (5.0 %, t 0.68).
- **F7:** The fall side is carried mostly by LTC and depends on few independent days. Over 20 days LTC shows 12.6 %, t 3.75 on 24 cases, against XMR at 8.0 %, t 1.64 and ZEC at 8.2 %, t 1.91. The whole fall side rests on 29 independent days and is positive in every year (6.4 % to 13.5 %).
- **F8:** The fall side's total move, before removing drift, is smaller and uncertain: 5.1 % over 20 days (t 1.53, 60 cases) and 2.2 % over 10 days (t 1.29). None of these returns carries funding, so the brief's own situation (funding against its usual level) cannot be read in this record.

## Ideas
- `133-05.g3.d3.b1.b1.e2.b1.c1_calm-sagging-month-keeps-falling` (from F2, F3, F6, F7): In a calm market, the lower a coin's 20-day return against its daily moves over those 20 days, the more the coin falls over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
