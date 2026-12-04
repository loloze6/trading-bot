---
line: 7.c no effect
backtest: 107-01_light-volume-fall-rebound_1d
idea tested: 107-01_light-volume-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3996 USD
---
## Findings
- **F1:** Within 3-day falls in choppy calm, lighter volume does not lead to a larger rebound at any horizon: the slope of excess return on the log volume ratio, clustered by day, is t +0.10 at 1 day (163 cases), +0.80 at 2 days (78), +0.33 at 3 days (51) and −0.83 at 5 days (36). At 5 days the lightest-volume tercile returned −2.1 % excess against +2.3 % for the middle tercile and −5.7 % for the heaviest, so the ranking is not monotone.
- **F2:** What the market did instead over 5 to 10 days: choppy calm falls kept drifting below the coin's normal move. The excess was −1.9 % over 5 days (t −1.12, 36 cases) and −4.0 % over 10 days (t −1.59, 17 cases), and the drift was concentrated where the coin was also down over 10 days (−3.5 %, t −1.73, 23 cases, against +1.1 % when up).
- **F3:** The grade that does show is the depth of the fall over a short horizon. The unclustered slope of excess return on the 3-day return among falls is t −3.02 at 2 days and −2.41 at 3 days, so a deeper fall gave a larger rebound. Scaled by the 20-day swing and clustered by day, the slope is t −1.67 at 2 days (78 cases).
- **F4:** The depth effect at 2 days sits in the deepest falls. On all choppy calm bars at 2 days, the deepest quartile of the swing-scaled 3-day return earned +1.44 % excess (45 cases), while the other three quartiles earned −1.06 %, −2.07 % and −0.78 %.
- **F5:** The depth effect at 2 days does not hold everywhere:
- **F6:** At 2 days, falls on volume below the 20-day average earned +0.46 % excess (47 cases) against −0.16 % for heavier-volume falls (31). Those light-volume falls were shallower (mean swing-scaled fall −0.59 against −1.20), so volume adds at most a small amount beyond depth.
- **F7:** The tested idea's size is below the cost of a trade. Its total move is +0.30 % per case against a 0.32 % round trip, and its unusual move is −0.16 % (t −0.21). Only a move several times larger, like the 2-day rebound after the deepest falls in F4, could pay.

## Ideas
- `107-01.c1_deep-quiet-dip-quick-rebound` (from F3, F4, F5, F6, F2, F7): In a choppy, calm market, after a coin's 3-day fall made on volume lighter than its own 20-day average volume, the larger that fall is against the coin's usual daily swing over the past 20 days, the more the price rises over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
