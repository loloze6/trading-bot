---
line: 7.d confirmed, not profitable
backtest: 137-01.b2_extreme-deep-heavy-breakout_4h
idea tested: 137-01.b2_extreme-deep-heavy-breakout
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4893 USD
---
## Findings
- **F1:** The coin's return over the 6 days before the breakout splits the effect in a graded way. I took one case per 3-bar grid cell, 4214 cases, in four groups of equal size by that 6-day return, with cuts at -1.7 %, +4.5 % and +13.4 %. The unusual 3-bar move rises from -0.26 % (t -2.10) through +0.12 % and +0.55 % (t 4.39) to +1.02 % (t 2.47). The 18-bar move rises the same way, from -1.11 % (t -3.04) to +2.18 % (t 3.14).
- **F2:** The 6-day return is not an effect on its own. On grid bars with no signal, the unusual 3-bar move is negative in every group (-0.60 %, -0.46 %, -0.48 %, -0.64 %). The signal's edge over those bars grows with the prior 6-day rise: +0.34 % (t 2.63), +0.58 % (t 5.11), +1.04 % (t 7.54), +1.65 % (t 3.90). The 6-day rise therefore strengthens the breakout and does not replace it, as the brief's theory of late buyers who chase an established move would expect.
- **F3:** The book's losses sit on the days after a 6-day fall. On days in a position, the book earns -3.8 bps a coin-day after a 6-day fall (1739 coin-days), against +24.5, +47.8 and +43.9 bps in the three higher groups. Coin-days that lost more than 1 % in the lowest group sum to -985 %, the largest of the four groups, while all its days in a position net -66 %. This lowest group is where the Calmar and the gap to holding are lost.
- **F4:** The grading holds in both halves of the explored windows. In w1 to w9 the unusual 3-bar move goes from -0.61 % to +1.88 % across the four groups; in w10 to w18 it goes from -0.12 % to +0.70 %.
- **F5:** The move keeps growing after 12 hours, so the information lies beyond a 3-bar hold:
- **F6:** Among the forecast levels, only the saturated forecast carries the effect: 3569 cases at the maximum give +0.44 % (t 3.51) over 3 bars. The cases below the maximum give -0.11 %, +0.34 % and -0.04 %.

## Ideas
- `137-01.b2.d1_breakout-after-six-day-rise` (from F1, F2, F3, F4): When a 4-hour bar closes above the highest price of the coin's previous 24 hours, deep against its average 4-hour range of the past 5 days and heavy against its bars of the past 5 days, the price rises over the next 12 hours. This holds only while the coin has risen over the past 6 days, and the rise grows with both the breakout's depth times volume and the coin's 6-day rise before it.
- `137-01.b2.d2_deep-breakout-held-three-days` (from F1, F2, F5, F6): When a 4-hour bar closes above the highest price of the coin's previous 24 hours, deep against its average 4-hour range of the past 5 days and heavy against its bars of the past 5 days, while the coin has risen over the past 6 days, the price keeps rising over the next 3 days. The rise grows with the breakout's depth times volume and with the coin's 6-day rise before it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
