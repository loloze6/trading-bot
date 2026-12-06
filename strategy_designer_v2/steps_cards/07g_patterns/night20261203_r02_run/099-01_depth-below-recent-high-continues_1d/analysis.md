---
line: 7.g patterns
backtest: 099-01_depth-below-recent-high-continues_1d
idea tested: 099-01_depth-below-recent-high-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2274 USD
---
## Findings
- **F1:** In the explore half the choppy calm regime holds only 97 non-overlapping 5-day cases, on 4 coins (LTC 42, BTC 28, XMR 23, ADA 4) and 9 windows, against the 494 cases on 12 coins that step 5 read over all windows, so any pattern here rests on a thin, concentrated sample.
- **F2:** Across those 97 cases the coins' mean 5-day return was -1.12 % and their excess over holding was -2.46 %, about equal across coins (BTC -2.24 %, LTC -2.25 %, XMR -2.10 %). This is the regime's own drift, a condition alone, not a graded situation.
- **F3:** Depth below the 30-day high graded the excess 5-day return in the idea's direction in this half: slope 0.0205 per standard deviation, day-clustered t 1.85 on 72 cases; deepest third -5.86 % against shallowest third +1.71 %. The full test found nothing (slope t -0.04 on 494 cases, deepest-minus-shallowest +0.03 %), so the other 8 coins and the later windows cancel it.
- **F4:** The strongest of the 14 bar features tried was nearness to the 20-day low (pos20), at t 2.09. The 30-day rise off the low (up30, t 2.04) and the 10-day return (t 1.76) were close behind. These features all measure the same thing as the depth (F3), and a best t near 2 among 14 tries is what chance alone would give.
- **F5:** The other angles showed nothing beyond noise:

## Ideas
- No ideas: In choppy calm markets for short positions, only the idea's own depth effect (F3, already refuted by the full test) and features that repeat it (F4) reached t near 2, which is not enough after 14 features and several groupings on 97 cases from 4 coins; no other pattern in the forecast, the bars, the weekdays, the windows or the book stood apart from chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
