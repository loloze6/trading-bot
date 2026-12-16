---
line: 7.c no effect
backtest: 133-03.e2.e2.e1_twenty-day-volume-lean_1d
idea tested: 133-03.e2.e2.e1_twenty-day-volume-lean
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5360 USD
---
## Findings
- **F1:** In rising calm bars on the 5-day grid, the cases with a positive forecast beat the coin's drift by +3.47 % (t 2.14, 118 cases), while the cases with a zero forecast trailed it by -0.41 % (t -0.45, 128 cases). The same gap holds at 1 day (+0.66 % t 2.87 against -0.28 %), at 10 days (+5.76 % t 2.00 against -1.66 %) and at 20 days (+9.47 % t 1.46 against -1.85 %). The lean separates the cases, but mostly at the zero line, where the long-only clip cut the test.
- **F2:** Inside the positive-forecast cases the grading is weak. The rank correlation of forecast with 5-day excess return there is 0.18, and the plan's slope t is 0.94. Across all rising calm grid cases, the deviation from the usual lean grades the 5-day excess return with t 2.38 (164 cases, 99 days) and the 10-day return with t 2.78 (79 cases, 46 days). The test read the effect only in the clipped half, where it is flat.
- **F3:** The raw 20-day lean, without the usual-lean base, grades as well or better. Its 5-day excess return runs from -2.90 % in its lowest quintile (t -2.15) to +4.19 % and +3.79 % in its top two (42 cases each). Its day-clustered t is 2.54 at 5 days (210 cases, 136 days) and 2.83 at 10 days (102 cases, 66 days). At 10 days its top two quintiles reach +11.4 % and +6.8 %, against -1.9 % to -3.3 % in the bottom three.
- **F4:** The lean is not price's own path in disguise. With the 20-day return and the 20-day share of up days added, the raw lean keeps t 2.03 at 5 days (196 cases) and t 2.74 at 10 days (97 cases). The 20-day return falls to t 0.98 and 0.05, and the up-day share to t -0.11 and 0.47. Alone, each of those two has t of only 1.06 to 1.22.
- **F5:** The effect holds in both halves of the explore windows and in both large and small coins. The top deviation tercile minus the bottom is +10.2 % vs -1.5 % in w1-9 (11 and 12 cases) and +4.1 % vs -2.4 % in w10-18 (44 and 43 cases). It is +4.6 % vs -2.9 % in BTC/ETH (38 and 39 cases) and +7.0 % vs -0.4 % in the other coins (17 and 16 cases). Positive-forecast cases are positive in BTC (+1.4 %, t 1.88, 47 cases) and ETH (+7.3 %, t 1.96, 35 cases).
- **F6:** The low-lean side shows the brief's distribution effect, even though the book cannot short it. The bottom raw-lean quintile loses in total, not only against drift: -1.31 % over 5 days and -0.46 % over 1 day, with 1-day excess -0.81 % (t -2.55, 221 cases). Every bottom-deviation-tercile cell is negative whatever the 20-day return (-0.5 % to -4.2 %).

## Ideas
- `133-03.e2.e2.e1.c1_raw-volume-lean-ten-days` (from F2, F3, F4, F5): In a rising calm market, the more a coin's mean volume on up days over its last 20 days exceeds its mean volume on down days, the more its price rises over the next 10 days.
- `133-03.e2.e2.e1.c2_usual-lean-volume-ten-days` (from F1, F2, F5): In a rising calm market, the more a coin's mean volume on up days over its last 20 days exceeds its mean volume on down days, compared with how that lean usually stands over its past two months, the more its price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
