---
line: 7.b inconclusive
backtest: 104-02.d1_stretch-with-close-near-low_1d
idea tested: 104-02.d1_stretch-with-close-near-low
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3679 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but just short of the bar: the slope t is 1.99 on 219 grid cases. The supporting check fails, with a mean excess 5-day return of -1.06 %, and the size is an unusual move of -1.57 % per case (t -1.99, 300 days; -0.146 of a usual 11.22 % move).
- **F2:** In the explore half the book acts on only 44 non-overlapping 5-day cases on three coins (ETH 18, XMR 15, XRP 11), with a slope t of 1.06 and a mean excess of -2.3 % (t -0.97). The slope is positive on every coin (t 0.05, 0.69, 1.04) and in both years (2020 t 0.34, 2021 t 0.98): the grade points the idea's way everywhere, but too weakly for this number of cases.
- **F3:** The negative mean comes from a few cases. Window w17 alone has a mean excess of -15.3 % on 9 cases (t -2.53), while w15 and w16 sit near 0 (-0.3 % on 13 cases, +0.8 % on 16). By forecast quartile only the second loses (-17.2 % on 11 cases); the lowest and highest quartiles gain +4.4 % and +3.8 %.
- **F4:** The graded relation does not live at a nearby horizon. Over 1 day its slope t is -0.77, over 3 days 0.72, over 5 days 1.06 and over 10 days 1.52: it grows with the horizon but stays under 2 everywhere.
- **F5:** On all rising agitated grid days (101 cases), the 3-day range against the 20-day swing has a 5-day slope t of 1.04 and a 10-day slope t of 1.29. The single day's range has a slope t of -0.02, and where the close sits in the range has 0.44. What grade there is comes from the several-day stretch, as the brief claims, but it is weak.
- **F6:** Splitting the rising agitated days by where the close sits gives no part where the effect shows clearly. Closes in the lower half have a slope t of 0.92 and a mean excess of -0.1 % (40 cases); closes in the upper half have a slope t of 0.61 and +2.3 % (t 1.18, 61 cases). By coin, the slope t is 0.75 (ETH), 1.77 (XMR) and 0.18 (XRP).
- **F7:** The regime holds on only 15 % of the coins' days (75 periods), and in the explore half it occurs on just four of the twelve coins (ETH, XMR, XRP, ADA). The test is starved of cases, and coins outside its list that have data in the folds would add independent ones.

## Ideas
- `104-02.d1.b1_stretch-near-low-more-coins` (from F1, F2, F3, F7): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against the volatility of its daily returns over the past 20 days, while its close sits in the lower part of that 3-day range, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
