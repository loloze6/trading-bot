---
line: 7.b inconclusive
backtest: 122-01.c1.b1_floor-break-all-coins_1d
idea tested: 122-01.c1.b1_floor-break-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3963 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but falls short of the bar: the weighted short-side excess 20-day move is +5.7 % with t 1.70, on 28 cases over 25 days (the effect check wants 30), and the same 19 coins over folds A to D were already all the daily data available.
- **F2:** The grading runs the opposite way to the idea. On the explore half, the 20-day excess fall after a rising-calm floor break rank-correlates negatively with the days since the previous break (Spearman -0.77 on 7 grid cases in round 1; -0.29 on 9 breaks in round 2). Breaks that came soon after an earlier one fell +17.4 % beyond drift over 20 days (t 2.65, 5 cases). Breaks after a long quiet stretch fell only +1.6 % (t 0.18, 5 cases). The plan's forecast gives its largest weight to long quiet stretches, which dilutes its weighted measure.
- **F3:** Without the plan's weighting, the effect is clear on the explore half and grows with the horizon. Over all 12 rising-calm breaks, the short-side excess move is +6.2 % at 10 days (t 2.26), +15.2 % at 20 days (t 2.58) and +20.8 % at 30 days (t 4.23). On other rising-calm days, one per 20-day cell, it is -2.5 % at 20 days (t -0.89, 69 cases). 86 % of the break cases have a positive 20-day excess fall.
- **F4:** The early bounce the idea and the plan require does not show clearly. On the explore half, the 2-day short-side excess after breaks is -0.4 % (t -0.20, 12 breaks), so the coin keeps falling slightly. Step 5 read a 2-bar bounce of only +0.74 % unsigned.
- **F5:** Breaks out of a wider prior 20-day range fall more than breaks out of a narrow one. Wide: +17.3 % over 20 days (t 3.08) and +24.1 % over 30 days (t 3.89), 6 cases. Narrow: +12.7 % (t 1.07) and +16.6 % (t 1.98), 6 cases. Across all breaks, the Spearman of range width with the 20-day fall is +0.43 (n 11).
- **F6:** The effect is not spread evenly across coins. The 20-day excess fall is +12.3 % on BTC (3 breaks), +43.9 % on XMR (2) and +24.4 % on ZEC (2), against -1.6 % on TRX (4 breaks). With the top 3 cases removed, the mean drops to +4.8 %, so the result rests on few episodes in this small sample.

## Ideas
- `122-01.c1.b1.b1_repeated-floor-break-slides` (from F2, F3, F1): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 20 days, and the fall is larger the sooner that break comes after the coin's previous close below its 20-day low.
- `122-01.c1.b1.b2_wide-range-floor-break-month` (from F3, F5, F4): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 30 days, and the fall is larger the wider the coin's high-to-low range over those previous 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
