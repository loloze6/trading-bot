---
line: 7.b inconclusive
backtest: 133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d
idea tested: 133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5623 USD
---
## Findings
- **F1:** The tested forecast carries almost no information: on the calm 10-day grid of the explore half, the 10-day excess return regressed on the recorded forecast has a slope t of 0.35 clustered by day (263 cases, 115 days), matching step 5's t of 0.39 on all windows. That forecast is clipped at 0 and standardised over its past 60 values.
- **F2:** The raw idea does point the predicted way. On the same calm cases, the 10-day excess return regressed on the unclipped scaled 20-day return gives a slope t of 1.62 clustered by day (221 cases, 93 days). The slope t is 1.71 over 5 days and 1.90 over 20 days (200 cases, 83 days), and 1.73 with the 60-value standardised version (179 cases).
- **F3:** The test's short-only forecast misses the part that carries the effect, the gap between weak and strong months. Among negative scaled returns alone, the slope is flat (t 0.09, 118 cases). Calm cases with a scaled return of zero or more beat those below zero by +3.2 % in 10-day excess return (-1.1 % against -4.3 %, Welch t 1.72). Over 20 days the gap is +4.9 % (-4.4 % against -9.4 %). By quintile, the lowest three average -4.3 %, -3.7 % and -6.6 %, and the top two +0.5 % and +0.3 %.
- **F4:** The effect lives in calm markets, and within them not in a falling trend. The unclustered 10-day slope t is 2.12 in calm (221 cases) against 0.28 in agitated (208 cases). Within calm, the clustered t is 0.28 under a falling trend (108 cases), 1.70 under choppy (59 cases) and 1.14 under rising (54 cases).
- **F5:** The sign holds on every coin with enough calm cases: clustered t of 1.61 on XMR (57 cases), 0.92 on ZEC (50) and 0.50 on LTC (78). It is not uniform over periods: 2018's calm cases slope the other way (t -1.97, 59 cases).
- **F6:** As tested, the idea is too small to trade. Its unusual move is +0.29 % per case over 10 days (t 0.38, 430 days), a strength of 0.022 and 0.9 times the 0.32 % cost of a trade, so the book loses (Sharpe -0.07). The two-sided 20-day gap in F3 (about 5 %) is many times that cost.

## Ideas
- `133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both` (from F2, F3, F4, F5, F6): In a calm market, the higher a coin's 20-day return against its daily moves over those 20 days, the more the coin rises over the next 20 days, and the lower that scaled return, the more it falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
