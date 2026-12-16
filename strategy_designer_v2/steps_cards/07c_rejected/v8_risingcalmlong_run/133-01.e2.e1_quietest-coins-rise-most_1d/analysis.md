---
line: 7.c no effect
backtest: 133-01.e2.e1_quietest-coins-rise-most_1d
idea tested: 133-01.e2.e1_quietest-coins-rise-most
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3737 USD
---
## Findings
- **F1:** Inside rising calm, quietness does not grade the move that follows at any horizon. The slope of the excess return on the 20-day/60-day swing ratio has t +0.64 at 5 days (123 cases), −0.17 at 10 days (60 cases) and −0.96 at 20 days (30 cases). The 10-day ratio quartiles do not order the outcome either: +7.0 %, −1.0 %, +5.8 %, +2.1 %, 15 cases each.
- **F2:** What the book earned in rising calm was mostly the coin's drift, not quietness. Over 20 days the mean total move on the regime's grid was +8.9 % against an excess of +3.5 % (t 0.89, 54 cases). The step-5 size gives the same picture: a total move of +5.76 % against an unusual move of +2.46 % with t 0.80.
- **F3:** The brief's own measure, the share of the last 20 days' volume traded on up days, orders the next 10 days' excess return in rising calm. By quartile from most down-volume to most up-volume, the mean excess was −2.0 %, +0.2 %, +6.2 % and +9.5 %, 15 cases each; the pooled slope has t 1.25 (89 cases).
- **F4:** The part of the up-day volume share that the share of up days does not explain predicts the excess return. Its slope t is 2.17 over the next 5 days (123 cases) and 2.01 over the next 10 days (60 cases), while the share of up days alone has t 0.57 and 0.60.
- **F5:** The difference between the up-volume share and the up-day share predicts with the same sign in both halves of the explore data at 20-day lookback. Over the next 3 days the t is 0.47 in w1–w9 (77 cases) and 1.65 in w10–w18 (224 cases); over 5 days it is 1.01 and 1.31; over 10 days 0.80 and 1.30.
- **F6:** After volume leaned to down days, falls were more frequent. By 10-day lean quartile, from down-day lean to up-day lean, the share of 5-day excess returns below zero was 63 %, 56 %, 47 % and 49 %.
- **F7:** Once the price path (the 20-day return, the share of up days, the 20-day swing) is held fixed, the up-volume share keeps a positive coefficient: t 1.14 over 5 days and 0.93 over 10 days at 20-day lookback. This is weak but the same sign throughout.

## Ideas
- `133-01.e2.e1.c1_up-day-volume-lean-beyond-path` (from F4, F5, F6, F7): In a rising calm market, the larger the share of a coin's last 20 days of volume that traded on its up days, beyond the share of its days that closed up, the more its price rises over the next 5 to 10 days.
- `133-01.e2.e1.c2_up-volume-share-predicts-rise` (from F3, F6, F2): In a rising calm market, the larger the share of a coin's volume over its last 20 days that traded on up days, the more its price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
