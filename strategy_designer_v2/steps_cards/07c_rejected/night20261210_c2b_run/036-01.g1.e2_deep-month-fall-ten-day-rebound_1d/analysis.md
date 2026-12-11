---
line: 7.c no effect
backtest: 036-01.g1.e2_deep-month-fall-ten-day-rebound_1d
idea tested: 036-01.g1.e2_deep-month-fall-ten-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3836 USD
---
## Findings
- **F1:** In falling agitated markets the coins rose over the next 10 days whatever the depth of the 30-day fall. Every quintile of the scaled 30-day fall had a positive mean excess return: +7.5 %, +3.4 %, +5.9 %, +5.3 % and +2.0 %, with 68 % to 84 % of cases up (pooled grid offsets). On the plan's own grid the mean excess was +5–6 % (t 2.16, 31 independent cases). So the market gave a rebound that was not graded by the fall.
- **F2:** The 30-day fall in units of swing did not grade that rise. Step 5's slope t was -0.34 on 174 forecast-above-0 cases. Across the ten 10-day grid offsets the slope t averaged 0.51 and ranged from -1.21 to 2.27, positive on only 6 of 10. The strategy's own forecast quintiles were not monotone either: +2.0 %, +5.3 %, +6.1 %, +3.6 % and +7.0 %.
- **F3:** The grading by the 30-day fall differed by coin, so it is not a general effect. Its correlation with the 10-day excess return was -0.60 on ETH (69 cases), -0.27 on XMR, +0.01 on LTC and +0.19 on ATOM, where a negative value means a deeper fall was followed by a larger rise.
- **F4:** The brief's own situation, a one-day fall against the 30-day daily swing, pointed the theory's way at short horizons where the 30-day fall was not tested.
- **F5:** A shorter run of falls graded the 10-day rise a little more steadily than the 30-day one. The scaled 10-day fall had a slope t averaging 0.69 across the ten 10-day grid offsets (positive on 7 of 10, minimum -0.39), against 0.51 for the 30-day fall. None reaches t 2, so the size cannot be told from zero.

## Ideas
- `036-01.g1.e2.c1_agitated-one-day-fall-rebound` (from F4, F1): In a falling, agitated market, the larger a coin's one-day fall against its 30-day daily swing, the larger its rise over the next three days.
- `036-01.g1.e2.c2_ten-day-slide-ten-day-rebound` (from F5, F1, F2): In a falling, agitated market, the larger a coin's fall over the last 10 days against its 30-day daily swing, the larger its rise over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
