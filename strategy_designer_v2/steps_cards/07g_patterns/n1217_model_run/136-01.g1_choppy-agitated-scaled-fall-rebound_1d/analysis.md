---
line: 7.g patterns
backtest: 136-01.g1_choppy-agitated-scaled-fall-rebound_1d
idea tested: 136-01.g1_choppy-agitated-scaled-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4372 USD
---
## Findings
- **F1:** In choppy markets (calm and agitated together), the deeper a one-day fall in units of the 20-day swing, the larger the coin's excess return over the next 2 days: slope -2.05 % per unit of z, t -2.77 on 323 non-overlapping falls. The same slope is -0.63 % (t -1.23, n 469) in falling markets and -0.04 % (t -0.07, n 703) in rising markets.
- **F2:** Inside the choppy market the grading shows under both agitations: choppy agitated has slope -3.33 % per z (t -2.19, n 138) and choppy calm has -1.42 % per z (t -1.80, n 185). Rises in choppy markets carry no such grading at 2 days (agitated -0.06 %, t -0.05; calm +0.37 %, t 0.44).
- **F3:** The choppy rebound is concentrated in the first two days. For choppy falls the slope on z is -1.14 % (t -1.91, n 664) at 1 day and -2.05 % (t -2.77) at 2 days, then fades at 3 days (-0.37 %, t -0.33) and 5 days (-2.71 %, t -1.34). In choppy agitated, falls deeper than one swing are followed by +3.25 % excess at 1 day (t 2.30, 50 days) and +5.96 % at 2 days (t 2.35, 24 days).
- **F4:** The choppy grading does not need a close near the low. Among choppy falls, those closing in the lowest third of the day's range have slope -2.04 % per z (t -2.44, n 158), and those in the middle third have -3.16 % (t -1.60, n 142). Only the 23 falls closing in the top third show nothing (-0.12 %, t -0.08).
- **F5:** The same graded rebound appears in falling agitated markets: slope -4.17 % per z (t -2.52, n 99), and falls of 1 to 2 swings gain +3.53 % excess (t 1.71). It is absent in falling calm markets (-0.37 %, t -0.71, n 370). The falling agitated case is already held on the regime map (047-01.b1, 036-01.g1.b1 and others: scaled fall rebound), so it is no discovery.
- **F6:** The book's gain is concentrated. Over 382 active days it earned a mean of 8.66 bps a day, and its 10 best days make 77 % of the total gain while its 10 worst days take back 59 %. The idea's per-case total move (+1.10 %) is 4.0 times the 0.28 % cost of a trade.

## Ideas
- `136-01.g1.g1_choppy-scaled-fall-rebound` (from F1, F2, F4, F6): In a choppy market, calm or agitated, the deeper a coin's one-day fall measured in units of its 20-day swing of daily returns, the larger its rise over the next two days, wherever the day closed in its range.
- `136-01.g1.g2_choppy-agitated-next-day-rebound` (from F2, F3): In a choppy, agitated market, the deeper a coin's one-day fall measured in units of its 20-day swing of daily returns, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
