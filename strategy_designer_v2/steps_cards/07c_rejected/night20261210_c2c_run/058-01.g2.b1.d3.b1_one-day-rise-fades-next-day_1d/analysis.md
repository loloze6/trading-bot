---
line: 7.c no effect
backtest: 058-01.g2.b1.d3.b1_one-day-rise-fades-next-day_1d
idea tested: 058-01.g2.b1.d3.b1_one-day-rise-fades-next-day
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4105 USD
---
## Findings
- **F1:** After rises in falling agitated markets the coin kept rising, so the short lost. After a positive 3-day return (z3>0), the short-direction raw return was -0.93 % over 1 day (t -2.59, 195 cases), -2.62 % over 3 days (t -2.80, 64 cases) and -4.39 % over 5 days (t -2.52, 37 cases), all on non-overlapping grids with each day's cases clustered.
- **F2:** Measured as the workflow does (minus the coin's normal drift), the scaled one-day rise points against the idea at every horizon past one day. The short-direction excess was -0.35 % over 1 day (t -1.09, 192 cases, 107 days), -2.33 % over 3 days (t -2.49, 63 cases, 33 days) and -4.67 % over 5 days (t -2.57, 34 cases, 18 days). The test's 1-day horizon is where this opposite effect is weakest.
- **F3:** The regime itself carried the move. On all its bars the coin rose +0.69 % over the next day (t 3.19, 363 cases), +2.00 % over 3 days (t 3.57, 120) and +3.42 % over 5 days (t 3.07, 72). The rise after an up day (2.62 % over 3 days) is only about 1.2 points more than after a flat or down 3 days (1.46 %, t -1.17, 46 cases).
- **F4:** The give-back does not grow with the size of the rise, so the brief's graded claim fails too. The Spearman rho between the scaled rise and the short excess was -0.086 over 1 day and 0.071 over 3 days. Across z3 quartiles over 3 days the short return was -2.44 %, -5.41 %, -0.87 % and -2.15 %, with no order. The largest third of one-day rises lost -0.56 % next day (t -1.11, 64 cases).
- **F5:** No sharper form of the rise rescues the short side.
- **F6:** The opposite effect is broad but rests on thin data. The 3-day short excess after 3-day rises was negative on all four coins with regime days: BTC -1.0 % (27), ATOM -1.4 % (11), XMR -2.4 % (12), ZEC -3.5 % (14). It was negative in 2018, 2020 and 2021 and positive only in 2019 (+1.3 %, 9 cases). The explore half holds only 364 regime bars, on 4 coins.

## Ideas
- No ideas: In falling agitated markets, few-day rises were followed by further rises (F1 to F3), not a give-back that grows with the rise (F4). No narrower case of the rise gave the short side a positive return (F5), so the theme's effect, a short after a rise in a falling agitated market, is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
