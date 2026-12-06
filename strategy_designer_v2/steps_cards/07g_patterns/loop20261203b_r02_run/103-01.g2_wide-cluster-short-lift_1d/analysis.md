---
line: 7.g patterns
backtest: 103-01.g2_wide-cluster-short-lift_1d
idea tested: 103-01.g2_wide-cluster-short-lift
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4013 USD
---
## Findings
- **F1:** In choppy calm grid cases (explore half, 146 cases), the 3-day range widening predicts the next day's excess return much more strongly than the 3-day one the idea tested: OLS t is 4.43 at 1 day, 2.31 at 3 days, 0.93 at 5 days and 0.37 at 10 days. The 5-day widening (3.67 at 1 day) and the 1-day widening (2.17 at 1 day) decay the same way.
- **F2:** Volume expansion carries the same signal at least as strongly as the range does. The 3-day mean volume over its 20-day mean has OLS t of 4.10 on the 1-day excess return and 2.91 on the 3-day. In a joint regression on the 3-day excess return, volume keeps t 1.77 while the range drops to t 0.36.
- **F3:** Splitting the 3-day range and volume widening at zero, wide clusters with heavy volume earn +1.01 % excess over 3 days (59 cases). Narrow clusters with light volume earn −1.53 % (57 cases), and wide clusters with light volume earn −0.15 % (14 cases).
- **F4:** The effect sits in the widest clusters. The top quintile of 3-day range widening averages +2.93 % excess over 3 days (t 1.32, 29 cases), while the four lower quintiles are all negative (−2.25 %, −1.38 %, −0.23 %, −1.14 %). The overall mean excess in the regime is −0.31 %.
- **F5:** The day's direction and close location do not explain the move, as the brief says.
- **F6:** The book's gain rests on a few days, which fits its failed Calmar (0.71 against 0.75 needed).
- **F7:** Across the other angles checked, nothing stands out beyond chance given how many were tried.

## Ideas
- `103-01.g2.g1_wide-cluster-next-day-lift` (from F1, F4, F5): In a choppy, calm market, the wider the coin's average high-to-low range over the last 3 days against its average daily range of the past 20 days, the larger its rise over the next day.
- `103-01.g2.g2_calm-chop-volume-surge-lift` (from F2, F3): In a choppy, calm market, the more the coin's average traded volume over the last 3 days exceeds its average daily volume of the past 20 days, the larger its rise over the next 3 days.
- `103-01.g2.g3_wide-heavy-cluster-lift` (from F2, F3, F5): In a choppy, calm market, the wider the coin's last 3 days against its 20-day average range, and the heavier their volume against its 20-day average volume, the larger its rise over the next 3 days, whichever way those days closed.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
