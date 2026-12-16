---
line: 7.e profitable but not proven
backtest: 133-03.e2.e2.e1_twenty-day-volume-lean_1d
idea tested: 133-03.e2.e2.e1_twenty-day-volume-lean
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5865 USD
---
## Findings
- **F1:** The test regressed the 5-day excess return only on the 284 cases with a positive forecast (t 0.94), but across all rising calm grid cases the contrast with the flat cases is clear: positive-forecast cases beat zero-forecast cases by +3.47 % against -0.41 % over 5 days (118 vs 128 cases, Welch t 2.09), +5.76 % against -1.66 % over 10 days (63 vs 58, t 2.07) and +0.66 % against -0.28 % over 1 day (599 vs 665, t 3.12).
- **F2:** On all rising calm grid cases, the slope of the excess return on the 20-day log ratio of up-day to down-day mean volume, read raw, has a day-clustered t of 2.79 over 1 day, 2.51 over 5 days and 2.99 over 10 days. The same lean read against its 60-day usual level has t 2.30, 2.35 and 2.85. The 20-day up-volume share is weaker (t 1.36 to 1.78).
- **F3:** The raw lean is graded over 5 days: its quintiles give excess returns of -1.02 %, +1.27 %, -0.73 %, +2.31 % and +6.41 % (about 39 cases each). Over 1 day the bottom quintile gives -81 bps and the top two give +66 and +56 bps (about 220 cases each).
- **F4:** The raw lean is not price's own recent path in disguise: its correlation with the 20-day return is 0.41, and its 5-day slope on the residual left after removing the 20-day return keeps t 2.16 (196 cases). The 20-day return alone gives t 0.75 to 1.31.
- **F5:** On the days of the regime, the book earns 30.0 bps a day. 10.8 bps of that is the coin's own rise and 19.2 bps is timing. The coin's next day is +81 bps while the book holds a position against +15 bps while it is flat (660 vs 604 coin-days, Welch t 2.21).
- **F6:** The gain is concentrated. ETH and BTC carry 1.83 and 1.33 of the 3.79 summed daily return, w14 and w15 carry 0.88 and 1.15, and the 30 best days make 92 % of the total. Of 345 trades, 66 % win, and the top 10 make 45 % of the net profit.
- **F7:** The positive-forecast 5-day excess is positive on ETH (+7.3 %, 35 cases), XRP (+5.5 %, 11), ZEC (+6.9 %, 12) and BTC (+1.4 %, 47), and negative on BCH, ATOM and DOGE (6, 4 and 3 cases).

## Ideas
- `133-03.e2.e2.e1.e1_raw-up-volume-lean-ten-days` (from F2, F3, F4, F5): In a rising calm market, the more a coin's mean volume on up days over its last 20 days exceeds its mean volume on down days, the more its price rises over the next 10 days.
- `133-03.e2.e2.e1.e2_lean-versus-usual-ten-days` (from F1, F2, F5, F7): In a rising calm market, the further a coin's 20-day up-day to down-day mean volume ratio stands above its own level of the past two months, the more its price rises over the next 10 days, rising least where the lean is furthest below its usual level.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
