---
line: 7.c no effect
backtest: 107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day_1d
idea tested: 107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3963 USD
---
## Findings
- **F1:** Over 5 days the effect is near significant. Inside rising calm, the 20-day return divided by the 20-day daily swing (r20n) has a positive slope at every horizon: t 1.05 at 1 day (877 cases, 570 days), 1.54 at 3 days (282 cases, 183 days), 1.81 at 5 days (170 cases, 109 days) and 1.48 at 10 days (84 cases). The idea as tested, measured next day, gave t 0.25.
- **F2:** Grouped into four quartiles of r20n, the mean excess return rises from the bottom quartile to the top. At 3 days it goes from -0.88 % to +1.99 %, roughly in order: -0.88, -0.32, +0.58, +1.99 %. At 5 days it goes from -1.91 % to +4.11 %, about 43 cases each. At 10 days it goes from -2.99 % to +6.10 %, 21 cases each.
- **F3:** The share of up days, the brief's own footprint, adds nothing beyond the rise. Alone it has t -0.10 at 1 day and t 0.75 at 5 days. With r20n alongside, up-day share turns negative: t -1.70 at 1 day and -1.07 at 5 days. r20n keeps its weight next to it: t 2.22 at 1 day and 2.35 at 5 days.
- **F4:** The tested component (the 20-day return over the past year's mean absolute 20-day return) is weaker than the swing-scaled rise. Its t is 0.78 at 1 day and 1.38 at 5 days, against r20n's 1.05 and 1.81. The path-efficiency ratio (net 20-day move over the sum of absolute daily moves) has t 0.88 at 1 day and 1.42 at 5 days.
- **F5:** The 1-day r20n slope is the same in both halves of the explore windows: w1–w12 t 0.77 (327 cases), w13–w18 t 0.78 (550 cases). By coin it is uneven: XRP correlation 0.32 (67 cases), BTC 0.06 (390), ETH -0.00 (291), ZEC 0.01 (101).
- **F6:** The move per case grows with the horizon while the cost stays fixed. One trade costs 0.32 %. The 1-day unusual move was +0.32 %, 1.0 times the cost. The top r20n quartile's 5-day excess is +4.11 %, more than ten times the cost.

## Ideas
- `107-03.e1.e3.e2.e2.c1_swing-scaled-rise-five-days` (from F1, F2, F3, F6): In a rising, calm market, the larger a coin's 20-day rise measured in units of its own daily swings over those 20 days, the more it rises over the next 5 days.
- `107-03.e1.e3.e2.e2.c2_above-pace-rise-five-days` (from F1, F4, F6): In a rising, calm market, the more a coin's 20-day rise exceeds its own past year's typical 20-day rise, the more it rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
