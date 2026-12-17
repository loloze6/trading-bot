---
line: 7.b inconclusive
backtest: 135-01.d2.d1_heavy-fall-two-day-hold_1h
idea tested: 135-01.d2.d1_heavy-fall-two-day-hold
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5537 USD
---
## Findings
- **F1:** The tested cases point the predicted way but are few and mixed. In the explore half there were 120 cases on 91 days, with a mean unusual 48-hour move of +0.71 % (t 1.07). By coin, ZEC was +3.77 % (t 2.07), BCH +0.43 % (t 0.62), XRP +0.15 % (t 0.22) and ATOM −0.85 % (t −0.39). By window, w13 was +3.17 % (t 1.97) and w11 was −1.81 % (t −3.35 on 5 cases).
- **F2:** Taking every in-regime 24-hour fall once a day gives 148 situation days, and they rebound against drift at every horizon. The mean is +1.29 % at 24 hours (t 2.45), +1.51 % at 48 hours (t 2.33) and +2.09 % at 96 hours (t 2.24), over 108 to 109 days. So the effect is on the idea's side, and the test's own 961 cases (t 1.50) are too thin for this data to show it clearly.
- **F3:** Within the falls, the grading is uneven.
- **F4:** The regime is narrow: 9 % of coin-days, and the cases come from only four coins in the explore half (ATOM, BCH, XRP, ZEC). Several of the brief's coins had little or no data in the tested windows (DOGE 1 window, ADA 5). The data available also holds BTC, ETH, LTC, XMR, LINK, TRX, UNI, SOL, NEAR, SUI, TAO and ONDO on hourly bars in folds A to D. That would multiply the falling-agitated cases.

## Ideas
- `135-01.d2.d1.b1_heavy-fall-rebound-more-coins` (from F1, F2, F4): In a falling, agitated market, a 24-hour fall rebounds over the next two days, larger the bigger the fall against the coin's usual daily swing over the past 30 days and the heavier its 24-hour volume against the coin's average day over the past 30 days, held for those two days only and out of the market once two days pass without a new fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
