---
line: 7.g patterns
backtest: 114-01.b1.b1_smooth-rise-in-rising-markets_1d
idea tested: 114-01.b1.b1_smooth-rise-in-rising-markets
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.5681 USD
---
## Findings
- **F1:** In the rising regime, on the 14-day grid of the explore windows, smoothness does not grade the next 14 days: the excess 14-day return's slope on the tested signal (28-day return × efficiency) is -0.004 (t -0.08, 234 cases), on the 28-day return alone 0.0004 (t 0.01), and on efficiency alone -0.037 (t -0.27).
- **F2:** Within rising-regime 28-day rises, the excess return does not grow with efficiency. By efficiency tercile it is +2.4 % (t 0.42), then +11.6 % (t 2.62), then +2.9 % (t 0.69), 54 cases each. All rises together earn +5.6 % (t 2.00, 162 cases), so the rising book is paid by a plain rise carrying on, not by a smooth one.
- **F3:** The theory's mirror, a smooth fall carrying on, is not graded in any trend. On the 14-day grid the slope of the excess return on the smooth-fall signal is -1.81 in choppy (t -1.09, 77 cases, 40 days), -4.99 in rising (t -1.85) and 0.16 in falling (t 0.09).
- **F4:** The one choppy pattern that looked like a smooth fall carrying on is not stable. The smoothest-fall tercile ends -9.5 % (t -2.71, 26 cases, not day-clustered), but the graded slope flips sign with the grid's start: -1.81 (t -1.09) at offset 0 against +4.28 (t 3.57) at offset 6, with 59 to 77 cases at each offset.
- **F5:** After a down day in a choppy market, the next one to two days are graded by the size of the fall, measured in its own 28-day daily swing. The one-day slope is 0.159 in strength units in choppy calm (t 2.07, 334 cases, 211 days). The two-day slope is 0.165 (t 2.18, 437 cases) on one grid and 0.187 (t 2.66, 506 cases) on the other. It is weak in w1–w9 (t 0.74) against w10–w18 (t 2.16), and the mean rebound alone is not sure (t 0.76).
- **F6:** The next-day mean by weekday is highest on Thursday, +0.74 % (t 4.20, 1219 coin-days), and on Friday, +0.58 % (t 3.77). These t's are not clustered by day across the 12 coins, and every weekday is positive within the coins' general drift.

## Ideas
- No ideas: The tested smoothness grading is absent here (F1–F3), and the choppy smooth-fall pattern is unstable across grid starts (F4). The only graded pattern that holds up is the down-day rebound in choppy markets (F5); at t 2.2–2.7 after about 50 angles it barely stands out, and it repeats ideas the map already holds in choppy calm and choppy agitated longs ("calm chop wide low close", "choppy agitated low close rebound"). The weekday effect (F6) is unclustered and sits within the coins' general drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
