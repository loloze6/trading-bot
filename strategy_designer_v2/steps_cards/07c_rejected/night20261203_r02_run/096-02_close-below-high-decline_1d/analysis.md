---
line: 7.c no effect
backtest: 096-02_close-below-high-decline_1d
idea tested: 096-02_close-below-high-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5943 USD
---
## Findings
- **F1:** Inside choppy calm markets, the length of the upper shadow against the coin's 30-day mean range does not predict the excess return. The slope's t is 1.32 at 1 day (403 cases), 0.17 at 3 days (134), 0.28 at 5 days (82) and -0.51 at 10 days (41). The 3-day quintiles are not ordered: the longest-shadow quintile ends at -0.13 % (t -0.09) and the shortest at -1.57 % (t -1.76).
- **F2:** The shadow's slope stays flat in every split tried. It is -0.18 for BTC, 0.44 for LTC and -0.49 for XMR, and between -0.56 and 0.71 in windows w3, w12, w13 and w18. It is 0.06 on down days and -0.15 on up days. It is -0.20 when the day's high reached the top half of the 20-day range (85 cases), and 0.19 when controlled for the close's place in that range. So the idea is not hiding in one coin, period, side of the day or location.
- **F3:** Outside the regime the shadow points the other way. A longer upper shadow is followed by a higher 3-day excess return (slope 0.0146, t 2.70, 1177 cases). Failed breakouts inside the regime (a high above the 20-day high, a close back below it) are followed by +1.18 % over 5 days (9 cases), against -2.83 % (t -2.86, 88 cases) for every other day.
- **F4:** What the market did instead in choppy calm is a general decline, whatever the shadow. The excess return over the coin's mean is -0.47 % at 1 day (t -2.41, 487 cases), -1.14 % at 3 days (t -2.08, 164) and -2.46 % at 5 days (t -2.69, 97). Outside the regime it is +0.05 %, +0.13 % and +0.28 % (t 0.55 to 0.67).
- **F5:** That decline is graded by where the day closes in the coin's range of the past 20 days. The lower the close, the larger the fall. The slope of the excess return on the close's place in the range has t 2.35 at 5 days (88 cases) and 1.87 at 3 days (146). It keeps t 2.11 at 5 days with the shadow's length controlled. Over 5 days the lowest third (place 0.17) falls 5.25 % excess (t -2.59, 4.29 % raw), the middle third 2.06 % and the top third 0.29 %. At 3 days the lowest quarter falls 3.11 % (t -2.14).
- **F6:** The ordering in F5 points the same way in each coin with enough cases, at 5 days: BTC t 1.31 (27 cases), LTC t 1.03 (37), XMR t 1.38 (20). It also holds in windows w12, w13 and w18 (t 0.50, 1.79, 0.93), but not in w3 (t -1.13, 10 cases).
- **F7:** The coin's 20-day return also orders the 5-day excess return in the regime: a lower past return is followed by a lower future one (slope t 1.65, 82 cases; t 1.30 at 3 days, 134 cases). Its 5-day return does the same (t 1.55 at 5 days). This is a continuation of weakness, not a reversal of a rejected push.
- **F8:** The tested idea is too small to trade. Its unusual move is -0.27 % per case (t -0.73, 489 days, strength -0.024), its total move is -0.49 %, and one trade costs 0.34 %. The book's Sharpe is -0.84 and its yearly return -47.2 %. The lowest-third closes in F5 move about 15 times the cost over 5 days.

## Ideas
- `096-02.c1_low-range-close-keeps-falling` (from F5, F6, F4, F3, F1): In a choppy, calm market, the lower a coin's close sits within its high-to-low range of the past 20 days, the larger the coin's fall over the next 5 days.
- `096-02.c2_weak-coins-keep-sliding` (from F7, F4, F5): In a choppy, calm market, the more a coin has fallen over the past 20 days, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
