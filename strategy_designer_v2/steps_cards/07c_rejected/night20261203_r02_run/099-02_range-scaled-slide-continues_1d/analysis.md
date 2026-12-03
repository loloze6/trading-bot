---
line: 7.c no effect
backtest: 099-02_range-scaled-slide-continues_1d
idea tested: 099-02_range-scaled-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4118 USD
---
## Findings
- **F1:** In the explore half, the idea's direction shows but stays weak. On the plan's 5-day grid (100 cases, 72 days, 4 coins), the slope of the 5-day excess return on depth below the 30-day high has a day-clustered t of -1.34 (recorded depth) or -1.88 (recomputed). On the five grid offsets it stays negative, from -0.81 to -1.88. So the full test's t of +0.20 over 494 cases must come from the windows and coins not shown here, which hold the other 8 coins.
- **F2:** Inside choppy calm, the effect is not graded. It sits only in the deepest third of depth: 5-day excess -4.5 % (total move -3.5 %) against -1.0 % (total +0.5 %) for the shallow third and -1.8 % (total -0.3 %) for the middle third, with 33 to 34 cases each. The plan's linear slope dilutes it.
- **F3:** The deep-third fall is larger and slightly surer over 10 days than over 5. The 10-day excess is -9.9 % (total -8.0 %) against -2.8 % for the shallow third. The depth slope's t over 10 days runs -0.90 to -2.24 across the ten grid offsets, against -0.81 to -1.88 over 5 days. Both are far above the 0.34 % cost of a trade, unlike the test's total move of -0.18 %.
- **F4:** The deep third falls most when the coin has just bounced, a failed rebound. Pooled over grid offsets (overlapping, informative only), deep cases with a 3-day rise have a 5-day excess of -9.5 % (n 41) and a 10-day excess of -22.1 % (n 35). Deep cases with a 3-day fall have -3.1 % (n 75) and -6.6 % (n 76). Shallow cases with a 3-day rise sit near 0: -0.07 % (n 105) and -2.0 % (n 100). On the single 5-day grid the same split reads -8.2 % (n 7) for deep after a 5-day rise.
- **F5:** The deep-third fall is the same on every coin shown: 5-day excess BTC -6.7 %, LTC -4.4 %, XMR -4.7 %, ADA -4.9 %; 10-day excess -13.1 %, -12.1 %, -11.4 %, -7.9 %. It is not the same across years: the deep third earned -15.4 % in 2020, -3.6 % in 2019 and -3.2 % in 2021, but +1.0 % in 2016. So its reliability rests heavily on one year.
- **F6:** Time since the 30-day high grades the 5-day move about as well as depth: t -2.01 on the plan's grid and -0.96 to -1.69 on the other offsets. Depth below the 60-day high grades it less (t -0.13 to -1.08). The slide that carries on is a recent one below a recent high.

## Ideas
- `099-02.c1_failed-bounce-below-high` (from F4, F2, F3, F5): In a choppy calm market, the more a coin has risen over the last 3 days while its close still sits deep below its highest close of the past 30 days (measured in units of its 30-day average daily range), the larger its fall over the next 10 days.
- `099-02.c2_range-scaled-slide-ten-days` (from F1, F3, F5): In a choppy calm market, the larger the gap between a coin's close and its highest close of the past 30 days, measured in units of its 30-day average daily range, the larger its fall over the next 10 days.
- `099-02.c3_aging-high-keeps-sliding` (from F6, F1): In a choppy calm market, the more days have passed since a coin's highest close of the past 30 days, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
