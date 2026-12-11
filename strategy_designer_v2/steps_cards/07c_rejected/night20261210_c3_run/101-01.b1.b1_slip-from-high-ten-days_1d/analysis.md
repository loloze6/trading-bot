---
line: 7.c no effect
backtest: 101-01.b1.b1_slip-from-high-ten-days_1d
idea tested: 101-01.b1.b1_slip-from-high-ten-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4185 USD
---
## Findings
- **F1:** The test found no effect. The plan's slope of the 10-day unusual move on the slip has t -0.86 over 313 grid cases, and the unusual move per case is -0.06 % (t -0.06 over 261 days, strength 0.001). The book lost money: Sharpe -1.45 and -27.24 bps a day in a position. The main reason is drift: rising calm coins went up, so the normal drift in the short's direction was -1.69 % per 10 days. In the explore half, rising calm grid cases rose a mean +4.0 % over 10 days.
- **F2:** In the explore half, the slip's slope on the unusual move in rising calm is negative at every horizon: -0.0183 at 5 days (t -3.28, 215 cases), -0.0373 at 10 days (t -3.25, 105 cases) and -0.0761 at 20 days (t -3.29, 46 cases). Within each coin and window, though, the slope disappears (t -0.73, -0.56 and -0.06). Within each year it is weak (t -1.73, -2.01 and -2.13). The relation comes from which windows hold the deep slips, not from timing inside a window.
- **F3:** The falls are only in the deepest slips. Rising calm cases with a slip under 2 usual moves rose a mean +5.0 % to +14.4 % over 10 days (69 cases), while the plan's forecast still shorted them at -4 to -10. Slips of 2 to 3 moves returned -0.8 % (17 cases) and slips of 3 to 5 moves returned -6.7 % (16 cases). Most of the book's short exposure sat on cases that kept rising.
- **F4:** Deep against shallow slips does not hold year by year. Deep minus shallow unusual move was +31.2 points in 2017, +5.5 in 2019, -10.7 in 2020 and -4.4 in 2021, with 1 to 35 cases a year.
- **F5:** In rising calm, the coin's past 20-day return grades the next 10 days' unusual move in the momentum direction. The lowest tercile averaged -4.3 %, the middle +0.8 % and the highest +6.3 % (35 cases each; slope t +3.01). The lowest tercile is also where the deep slips sit (mean slip 3.0 usual moves against 0.7 in the highest).
- **F6:** By coin, the 10-day slip slope in rising calm is negative but not sure on each: BTC t -1.95 (35 cases), ETH t -1.95 (32 cases), XMR t -1.17 (13 cases).
- **F7:** Outside rising calm the slip slope differs by regime: choppy calm t -4.37 (64 cases), falling agitated t +3.78 (51 cases, a rebound), rising agitated t -1.78 (147 cases). The behaviour is not specific to calm uptrends.

## Ideas
- `101-01.b1.b1.c1_weak-month-keeps-falling` (from F5, F3, F1): In a rising, calm market, the lower a coin's 20-day return, the larger its fall over the next 10 days.
- `101-01.b1.b1.c2_slip-from-high-twenty-days` (from F2, F3, F6): In a rising, calm market, the more of its 30-day usual daily moves a coin's close has slipped below its highest close of the past 20 days, the larger its fall over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
