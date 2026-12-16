---
line: 7.e profitable but not proven
backtest: 133-01.e2.e1.e1_young-calm-uptrend-continues_1d
idea tested: 133-01.e2.e1.e1_young-calm-uptrend-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5873 USD
---
## Findings
- **F1:** Most of the book's gain is the coin's own drift. On the 722 rising-calm coin-days, the position averaged 0.81 and earned 47.0 bps a day. Of that, 29.3 bps is the position times the coin's mean daily return, leaving only 17.7 bps of timing. Simply holding the coin on those days earned 44.6 bps a day.
- **F2:** The gain rests on a few days. The 20 best coin-days carry 93 % of the summed gain (top 10: 60 %). Without them the book's summed gain is 0.23, against the 2.02 the drift alone would give on the remaining days. On the book's daily returns, dropping its 10 best days cuts its Sharpe from 2.36 to 1.03, below holding's 1.13 on the same days.
- **F3:** The gain sits in one period. Windows w14 and w15 (2020) give 2.66 of the 3.39 summed gain, and 2020 gives 2.75. In 2021 (w18) the book lost 0.13 on 209 coin-days where the drift alone would have earned 0.49. Book and holding are close in every window with days (w15: 81 vs 83 bps a day; w11: 27 vs 24).
- **F4:** The age profile is a spike, not a smooth fade from youth. On the non-overlapping 10-day grid, the coin's 10-day return is +17.0 % at 14–34 days into rising calm (17 cells), against +2.0 % at 0–14 days, +1.4 % at 34–60 days and −1.1 % at 60–100 days. The 14–34-day gain of 1.55 comes almost entirely from window w14. Age alone has no slope on the excess 10-day return (t −0.98, 59 cells).
- **F5:** The brief's volume lean adds nothing once the price path is known. Alone, the up-day volume share over 10 days predicts the excess 10-day return (slope 0.289, t 1.94, 59 cells; t 2.60 on raw returns over 65 cells). With the 10-day return added it falls to t 0.71, and with the count of up days added to t 1.25. Its sign also flips by window (correlation +0.34 in w15, −0.17 in w18).
- **F6:** What timing there is comes from the recent rise scaled by the coin's swing, an idea already held in rising calm long (058-03, 107-01.e2.e1, 107-03.e1.e1.e1). The 10-day return over the 20-day swing gives a slope of 0.054 with t 2.68 on 59 cells.

## Ideas
- No ideas: The book earns the coin's drift in rising calm (F1), carried by a few 2020 days (F2, F3), and its only timing is the swing-scaled recent-rise continuation the map already holds (F6). Neither the uptrend's age (F4) nor the brief's volume lean once price is known (F5) leaves an effect worth a new test.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
