---
line: 7.b inconclusive
backtest: 103-01.d1_scaled-sharp-drop-three-day-rebound_1d
idea tested: 103-01.d1_scaled-sharp-drop-three-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4058 USD
---
## Findings
- **F1:** The test's 3-day horizon is where the effect has mostly faded. On the in-regime non-overlapping grid, the t of the slope of excess return on the record's forecast is 3.72 over 1 day (768 bars, 358 with forecast above 0), 2.17 over 2 days (383 bars) and 0.83 over 3 days (258 bars). The top quarter of forecasts earns +3.23 %, +4.61 % and +2.65 % at those horizons, against +0.27 %, +0.11 % and +0.35 % for the rest.
- **F2:** The next-day rebound is concentrated in the deepest falls. In the regime, scaled falls beyond -1.5 are followed by an excess next-day return of +3.27 % (55 cases on 41 days, day-clustered t 2.06). Shallower down days give +0.65 % (259 cases, t 1.32) and up days give -0.15 % (365 cases, t -0.33).
- **F3:** Over 1 day the rebound grows with the size of the scaled fall, fastest at the extreme. In the regime it is +0.62 % (t 1.19) for falls of 0 to -0.75, +0.71 % (t 1.14) for -0.75 to -1.5, +3.22 % (t 2.50) for -1.5 to -2.5 and +3.39 % (t 1.58) for falls beyond -2.5. The linear slope on the scaled fall has t 3.44 over 1 day, against 0.46 over 3 days.
- **F4:** The 1-day effect is broad and the 3-day effect is not. Over 1 day, in-regime down days give a positive excess return in 5 of 6 coins (XMR +2.28 % t 2.69, BTC +1.55 % t 1.98; XRP alone is negative, -0.88 %) and in all 5 years (+0.83 % to +2.34 %). Over 3 days the excess return splits across coins: XMR +5.76 % (t 2.36), ZEC +2.00 %, BTC -0.79 %, LTC -0.79 %, XRP -4.97 %.
- **F5:** After the deepest in-regime falls, days 2 and 3 add only noisy gains. Day 1 is +3.61 % (t 2.24), day 2 is +1.29 % (t 1.33) and day 3 is +2.12 % (t 1.42). Holding three days therefore dilutes a sharp next-day repayment with ordinary market moves, which is why the test's t (1.32) fell short.
- **F6:** The effect is weaker outside the choppy agitated regime. There, next-day excess returns are +1.12 % (t 2.28) for falls beyond -2.5 and +0.28 % (t 1.02) for -1.5 to -2.5, against +3.39 % and +3.22 % inside the regime.

## Ideas
- `103-01.d1.b1_scaled-sharp-drop-next-day-rebound` (from F1, F2, F3, F4, F5, F6): In a choppy, agitated market, the larger a coin's one-day fall measured against its own average absolute daily return over the past 20 days, the larger its rise over the next day, with the rise growing fastest among the deepest falls.
- `103-01.d1.b2_three-day-rebound-more-coins` (from F1, F5): In a choppy, agitated market, the larger a coin's one-day fall measured against its own average absolute daily return over the past 20 days, the larger its rise over the next three days, with the rise growing fastest among the deepest falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
