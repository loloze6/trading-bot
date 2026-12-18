---
line: 7.c no effect
backtest: 137-01_choppy-fall-convex-rebound_1d
idea tested: 137-01_choppy-fall-convex-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4064 USD
---
## Findings
- **F1:** In the choppy regime the next-day rebound after a down day grows in proportion to the fall: the excess return on the fall in 20-day swings has a slope of +1.29 % per usual move (day-clustered t 2.91; 1022 cases on 605 days). The squared term's t of 2.59 comes entirely from the 20 falls deeper than 3 usual moves (+7.53 %, t 3.06). Without them, the squared term turns negative (-0.43 %, t -0.98) while the slope stays positive (+0.68 %, t 1.85).
- **F2:** The rebound is not convex in shape; it switches on near one usual move. Falls of 1 to 2 moves are followed by +1.31 % excess (t 2.93, 185 cases; total +1.62 %, 64 % of next days up). Falls under one move give -0.05 % (765 cases). Falls of 2 to 3 moves give -0.29 % (t -0.41, 56 cases).
- **F3:** Inside the choppy regime the rebound sits in agitated periods. Choppy falls beyond one usual move return +2.73 % next day when agitated (t 2.97, 76 cases), against +0.56 % when calm (t 1.07, 96) and +1.30 % when the agitation is unknown (t 1.80, 89).
- **F4:** The effect is specific to choppy markets and to the long side. In rising or falling markets, falls of 1 to 2 moves return +0.92 % (t 1.33, 604 cases), and the slope over all days is flat (rising t -0.52, falling t 0.93). On choppy up days the next-day return does not follow the rise (slope +0.01 %, t 0.07, 1074 cases).
- **F5:** The rebound is a one-day effect. On non-overlapping 3- and 5-day returns the choppy down-day slope weakens (t 1.93 and 1.99, 315 and 215 cases), and the squared term vanishes (t 0.63 and 0.30).
- **F6:** The proportional rebound is broad across coins and years. The slope over all choppy days is positive on 9 of 10 coins: ZEC t 3.12, LTC t 2.39, BTC t 1.65, the rest smaller, and TRX slightly negative (t -0.20). It is positive in all six years (2018 t 2.32, 2020 t 2.05, 2021 t 0.15).
- **F7:** Step 5's measure used the 60-day standardised scaled return, not the plain scaled fall, and found a squared term t of 0.43. This is consistent with the effect being linear, which a test for convexity cannot confirm. On falls of 1 to 2 moves, the total move of +1.62 % is about 5.8 times the 0.28 % cost of a trade.

## Ideas
- `137-01.c1_choppy-fall-proportional-rebound` (from F1, F2, F4, F6, F7): In a choppy market, the next-day rise after a down day grows in proportion to the day's fall measured in units of the coin's 20-day daily swing, so a fall of one or two usual moves is followed by a clearly larger rise than a small down day.
- `137-01.c2_choppy-agitated-fall-rebound` (from F3, F1, F5): In a choppy, agitated market, the next-day rise after a down day grows with the day's fall measured in units of the coin's 20-day daily swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
