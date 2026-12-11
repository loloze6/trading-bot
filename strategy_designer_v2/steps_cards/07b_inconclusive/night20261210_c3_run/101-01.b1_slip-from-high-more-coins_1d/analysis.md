---
line: 7.b inconclusive
backtest: 101-01.b1_slip-from-high-more-coins_1d
idea tested: 101-01.b1_slip-from-high-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5602 USD
---
## Findings
- **F1:** On the explore half (w1 to w18), the effect is on the idea's side and clear at every horizon: the slope of the coin's excess return on the raw slip is positive with day-clustered t 3.60 at 10 days (105 cases, 59 days) and 3.67 at 20 days (46 cases, 26 days); step 5's full-data slope is the same sign but reaches only t 1.32 (188 cases, 77 days), so the later windows carry it weakly.
- **F2:** The test measured a transformed signal, not the idea's slip itself: the forecast is restandardised against its own past 60 values, and on the same cases it has a lower t than the raw slip in 30-day usual moves (2.47 against 3.67 at 20 days; 2.95 against 3.60 at 10 days), even though the two correlate at 0.90.
- **F3:** The effect is graded but sits on a strong rising drift. At 20 days the slip quintiles run from deepest to shallowest at excess -16.9 %, -9.0 %, +12.1 %, +4.1 %, +22.9 % (raw +29.3 % and 22 % negative at the high, against -10.2 % and 90 % negative at the deepest). The deepest 20 % against the rest gives -16.9 % against +7.5 % excess (Welch t -2.81, 10 cases).
- **F4:** A short book loses even though the relation is real. The forecast is short on every bar below the high, and those shallow-slip cases rise. As a result the size per case is -0.43 % unusual move in the short direction (t -0.21), the book's Sharpe is -1.78, and its yearly return is -85.8 %.
- **F5:** The 10-day horizon doubles the cases and keeps the gradient: quintiles from deepest to shallowest at -9.4 %, +1.2 %, -0.1 %, +2.5 %, +10.5 % excess (76 % negative in the deepest, 19 % at the high).
- **F6:** The relation does not rest on one coin or one year. The 20-day correlation of slip with excess return is positive on BTC (0.29, n 15), ETH (0.59, t 2.51, n 14) and XMR (0.80, t 2.70, n 6). By year it is 0.74 in 2016, 0.36 in 2020 and 0.49 in 2021, with 2019 near zero (0.07, n 9).

## Ideas
- `101-01.b1.b1_slip-from-high-ten-days` (from F1, F2, F3, F5, F6): In a rising, calm market, the more of its 30-day usual daily moves a coin's close has slipped below its highest close of the past 20 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
