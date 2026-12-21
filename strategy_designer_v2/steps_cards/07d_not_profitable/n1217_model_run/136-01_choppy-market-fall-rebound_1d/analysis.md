---
line: 7.d confirmed, not profitable
backtest: 136-01_choppy-market-fall-rebound_1d
idea tested: 136-01_choppy-market-fall-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3817 USD
---
## Findings
- **F1:** The book fails only on Sharpe minus holding's Sharpe (-0.008). It spends its exposure on falls too small to carry the effect: on choppy 2-day grid bars, falls under one 20-day swing give an excess 2-day return of -0.22 % (t -0.33, 363 cases, 243 days), yet the book holds a position on 92 % of them at a mean allocation of 0.50. Only falls over one swing earn: +2.00 % excess (t 1.96, 111 cases, 76 days; total move +2.82 %, ten times the 0.28 % cost of a trade).
- **F2:** The rebound sits in the choppy agitated market. There, falls over one swing give +5.49 % excess over 2 days (t 2.25, 34 cases, 28 days). In choppy calm or unknown agitation the same falls give +0.46 % (t 0.49, 77 cases, 54 days).
- **F3:** Agitation alone is not the effect. On choppy agitated grid bars without a large fall, the excess 2-day return is +0.03 % after up days (t 0.03, 182 cases) and -0.26 % after falls under one swing (t -0.26, 117 cases), against +5.49 % when the large fall is present. Agitation belongs to the idea's own theory: an urgent seller paying a discount to range buyers is larger and more frequent when swings run high.
- **F4:** The book's gain is concentrated where the effect lives. On choppy agitated days its Sharpe is 1.86 against holding's 1.56 (738 days). Its residual exposure on up days (mean allocation 0.21, in position 37 % of them) earns -0.64 % excess (t -1.29, 533 cases), and that dilutes the book down to holding's Sharpe overall.
- **F5:** The rebound is a two-day move. Over 4 days the excess after falls over one swing shrinks to +0.43 % (t 0.23, 58 cases), so a longer hold would not help. The case grows with the fall in the choppy subset (correlation of fall size with excess return 0.13 on falls), and in the explored windows it is positive in every window group: w1-6 +1.89 %, w7-12 +0.93 %, w13-18 +2.53 %.

## Ideas
- `136-01.d1_agitated-choppy-fall-rebound` (from F1, F2, F3, F4, F5): In a choppy, agitated market, the deeper a coin's one-day fall measured in units of its 20-day swing of daily returns, the larger its rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
