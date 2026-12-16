---
line: 7.b inconclusive
backtest: 122-01.c1_floor-break-slides-slowly_1d
idea tested: 122-01.c1_floor-break-slides-slowly
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.4140 USD
---
## Findings
- **F1:** The tested result points the way the idea predicts but falls short of the bar: a forecast-weighted mean short unusual 20-bar move of +3.48 % with t 1.21, over 38 cases on only 32 distinct days. That day count is barely above the plan's floor of 30, so the test had too few independent days to show an effect of this size.
- **F2:** The effect grows with the horizon, as the idea's "bounce, then a slide over weeks" says. On the explore windows, with non-overlapping cases per horizon, the short unusual move after a rising-calm floor break is -0.43 % at 2 days (t -0.20, n 12), +0.18 % at 5 days (n 10), +5.34 % at 10 days (t 1.80, n 9), +18.7 % at 20 days (t 2.30, n 7, 86 % positive) and +21.9 % at 40 days (t 2.67, n 4).
- **F3:** Other rising-calm days show no such fall: their 20-day short unusual move is -4.1 % (t -1.14, n 55) and their 10-day move is -2.3 % (t -1.25, n 101). The gap is in the direction the brief claims.
- **F4:** The case base is very small. The explore windows hold 864 rising-calm coin-days but only 12 floor-break days, and the 20-day grid cases fall on 4 coins (BTC 2, TRX 2, XMR 2, ZEC 1) and in 3 years. The 5 largest cases make 112 % of the summed 20-day move, so a few episodes carry the result.
- **F5:** The grading the test weighted by runs the wrong way on these few cases. The Spearman correlation between the age since the previous break and the 20-day short move is -0.70: the short-age tercile shows +27.6 %, the long-age tercile -3.1 % (2 cases each). Weighting by the quiet time dilutes the measured mean (+3.48 % weighted against +3.31 % unweighted in step 5), and cases this few cannot settle the grading.
- **F6:** Within 10 days, 64 % of the breaks close back above the broken 20-day low at least once. This fits the early bounce the idea expects, and it adds noise to any horizon shorter than 20 days.

## Ideas
- `122-01.c1.b1_floor-break-all-coins` (from F1, F2, F3, F4): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 20 days, after a bounce in the first two days, and the fall is larger the longer the coin had gone without such a break before it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
