---
line: 7.b inconclusive
backtest: 133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce_1d
idea tested: 133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3881 USD
---
## Findings
- **F1:** The result is on the side the idea predicts but below the bar. Over 1047 cases the mean unusual 3-day move is +1.17 % with a day-clustered t of 1.75 over 316 crash days. On the explore half (w1 to w18) the same measure is +2.32 % with t 2.11 over 452 cases on 210 days, so the effect is there but too noisy for this data to show clearly.
- **F2:** The effect is spread across coins rather than carried by one: 8 of the 10 coins have a positive mean 3-day unusual move. ADA is +3.5 % (t 2.11, 45 cases), XMR +2.2 % (t 2.14, 89 cases) and DOT +4.0 % (t 1.96, 30 cases); only XRP is negative (-1.3 %, t -0.89, 65 cases). Many coins add only 12 to 30 cases each, because they ran in few windows.
- **F3:** Much of the noise comes from the periods, which the market's own swings dominate. By year, 2017 is +4.8 % (t 2.48, 34 days) and 2021 +5.0 % (t 2.14, 49 days), while 2018 is -3.0 % (t -2.18, 60 days). By window, the means run from -6.9 % (w7) to +7.9 % (w16), and most windows hold under 25 crash days.
- **F4:** The bounce is largest just after the crash day and fades with time. The mean unusual move is +2.63 % at 1 day (t 2.31, 454 cases), +2.32 % at 3 days (t 2.11), +1.83 % at 5 days (t 1.29) and +2.25 % at 10 days (t 0.82). The plan's 3-day horizon still sits where the evidence is strongest.
- **F5:** The grading is roughly in the idea's direction, but it is weak.
- **F6:** The size covers the cost. The total move per case is +1.53 %, 4.4 times the 0.34 % cost of a trade, and the unusual move alone is 3.4 times that cost. What the idea lacks is independent crash days, not size; more coins in the same folds would add cases on the same and other crash days.

## Ideas
- `133-06.b2.b1.b3.d2.b1_crash-laggard-bounce-more-coins` (from F1, F2, F3, F6): A coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell sharply, rises over the next three days; the rise grows steeply with the size of the other coins' fall, and the deepest falls carry most of it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
