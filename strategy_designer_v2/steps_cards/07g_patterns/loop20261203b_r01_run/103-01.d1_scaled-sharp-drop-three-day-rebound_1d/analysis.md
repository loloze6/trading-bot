---
line: 7.g patterns
backtest: 103-01.d1_scaled-sharp-drop-three-day-rebound_1d
idea tested: 103-01.d1_scaled-sharp-drop-three-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4119 USD
---
## Findings
- **F1:** In choppy agitated bars, the next-day excess return after down days is concentrated in the deepest fifth of falls scaled by the 20-day mean absolute daily return (scaled fall from -6.65 to -1.37): +3.92 % (t 3.41, 65 cases); the next fifths give +0.67 % (t 0.98), -0.19 %, +0.27 % and +1.36 % (t 2.04). Over all choppy agitated days, the lowest scaled-return fifth gives +2.35 % the next day (t 3.62, 140 cases), and the other four fifths lie between -0.34 % and +0.43 % (|t| < 0.75).
- **F2:** The rebound is spent on the first day: for the deepest fifth of falls, the second day's excess is +0.48 % (t 0.78) and the third day's +1.31 % (t 1.20). On the three-day grid, the lowest scaled-return fifth gives +1.97 % (t 1.42, 47 cases). This is why the tested three-day idea read a slope t of only 1.32.
- **F3:** Among choppy agitated down days, an OLS of the next-day excess return on fall depth and on a close near the low gives fall depth t 4.38 (slope 0.019 per unit of scaled fall) and close location t -0.92. Over all choppy agitated days, fall depth gives t 3.66 and a low close t 0.52. The fall's size carries the rebound; where the day closes in its range adds nothing once the size is known.
- **F4:** The deep-fall next-day rebound (scaled fall under -0.88) is positive in 9 of 10 explore windows (only w4 is about 0, -0.08 %, 17 cases) and on all 6 coins with cases: +1.67 % to +3.39 %, n 14 to 37 each.
- **F5:** It is specific to the agitated, directionless market: the same deep falls give a next-day excess of -0.04 % in choppy calm (t -0.10, 148 cases) and +0.34 % in rising agitated (t 0.82, 305 cases). Falling agitated, outside the box, also shows one: +1.41 %, t 3.19, 91 cases.
- **F6:** Per case, the deepest fifth's next-day unusual move (+3.92 %) is about 14 times the 0.27 % cost of a trade. The three-day total move of the tested book (+1.01 %) is 3.7 times that cost. A one-day hold on the deepest falls keeps the move and drops the two diluting days.

## Ideas
- `103-01.d1.g1_scaled-fall-next-day-rebound` (from F1, F2, F3, F4, F5, F6): In a choppy, agitated market, the larger a coin's one-day fall measured against its own average absolute daily return over the past 20 days, the larger its rise over the next day, with nearly all of the rise coming after the deepest falls and none of it carried into the second and third days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
