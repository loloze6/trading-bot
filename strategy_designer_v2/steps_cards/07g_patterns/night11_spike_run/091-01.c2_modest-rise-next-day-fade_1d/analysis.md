---
line: 7.g patterns
backtest: 091-01.c2_modest-rise-next-day-fade_1d
idea tested: 091-01.c2_modest-rise-next-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4575 USD
---
## Findings
- **F1:** In falling markets (60-day return below -10 %), up days with a scaled rise between 0 and 1 usual moves are followed by a next-day move, net of the coin's drift, of -1.48 % when the coin's 30-day swing is above its past-year median (229 cases, 107 days, day-pooled t -2.88, strength -0.25). The same days with a swing at or below the median are followed by only -0.10 % (507 cases, t -0.31).
- **F2:** Among those modest up days in falling markets, the next-day move falls steadily as the 30-day swing rises against its past-year median. By quintile of that ratio it is +0.77 % (ratio 0.57, t 1.34), -0.33 % (0.74), -0.89 % (0.86, t -1.94), -0.78 % (1.02) and -1.43 % (1.61, t -2.18), about 147 cases each.
- **F3:** The tested grading, the smaller the rise the larger the fall, does not hold inside the agitated cases. By quintile of the scaled rise the next-day move is -1.12 %, -1.03 %, -1.99 %, -1.78 % and +0.39 % (63 cases each), and the Spearman correlation of rise with next day is -0.04. The fade comes from agitation, not from the rise's smallness.
- **F4:** The fade lasts one day only. On the second day after a modest agitated up day the coin moves +0.59 % (t 0.94, 221 cases), and the 2-day grid gives -0.32 % (t -0.30).
- **F5:** The agitated fade holds on each coin with enough cases: BCH -2.09 % (t -2.13), LTC -2.18 % (t -3.04), XMR -1.79 % (t -2.51) and XRP -1.53 % (t -2.76). It weakens over time: by year it is -2.78 % (2018), -2.35 % (2019), -0.86 % (2020) and -0.16 % (2021).
- **F6:** The book spreads its shorts over calm and agitated falling days alike, and it gains on its largest-forecast positions:
- **F7:** No weekday stands out in falling markets; the largest is Saturday at +0.60 %, t 1.64. The close's place in the day's range on falling up days shows no grading either, with quartiles at -0.33 %, -0.62 %, 0.00 % and -0.63 %, all |t| < 1.5.

## Ideas
- `091-01.c2.g1_agitation-graded-up-day-fade` (from F1, F2, F3, F4, F5): In a falling market, the more a coin's swing over the past 30 days exceeds its usual swing over the past year, the more a modest one-day rise is given back over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
