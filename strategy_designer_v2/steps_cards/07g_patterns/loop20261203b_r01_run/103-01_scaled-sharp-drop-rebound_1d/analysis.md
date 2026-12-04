---
line: 7.g patterns
backtest: 103-01_scaled-sharp-drop-rebound_1d
idea tested: 103-01_scaled-sharp-drop-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3894 USD
---
## Findings
- **F1:** In choppy agitated bars (700 coin-days in the explore half), down days in the deepest fifth of their 3-day return scaled by the 20-day mean absolute daily return were followed by a next-day excess return of +3.82 % (t 3.26, 65 cases). The other four fifths gave +0.29 %, +1.72 %, -0.23 % and +0.44 %. This is larger than the one-day-fall grading the idea uses.
- **F2:** Among down days, those whose previous day was also in the deepest fifth of scaled falls rose +2.87 % the next day (t 3.27, 65 cases). The other fifths gave +0.35 % to +1.34 % (t 1.3 or less). The rebound is carried by a fall that has lasted two days, not one.
- **F3:** Among sharp falls (one-day scaled fall below -1, 113 cases), those in the deepest third of the 10-day scaled fall rose +5.24 % the next day (t 2.79, 38 cases), against +0.78 % and +1.48 % in the other thirds. Across all down days, the 10-day fall's deepest fifth gave +2.78 % (t 1.99) and its shallowest fifth gave -0.28 %.
- **F4:** The one-day scaled fall alone grades unevenly. Next-day excess was +7.50 % below -3 (t 1.88, 13 cases), +3.28 % between -3 and -2 (t 2.39, 16 cases), and +2.93 % between -2 and -1.5 (t 1.81), but only +0.94 % between -1.5 and -1 and -0.17 % between -1 and -0.5. The book's forecast fifths show the same convex shape: +4.03 % in the top fifth (t 3.59) against -0.39 % to +0.85 % in the middle three.
- **F5:** The close near the day's low did not grade the rebound among sharp falls. In the lowest third of close location the next day gave +1.04 % (t 1.29), against +3.74 % and +2.80 % in the other two thirds. The day's range grades U-shaped (+1.95 % narrowest fifth, +3.30 % widest fifth, about 0 in between). Neither stands as a graded effect.
- **F6:** The book's gain is concentrated: its top 5 % of nonzero coin-days carry 97.7 % of its summed return (462 coin-days, mean 42.8 bps). The per-case move in its deepest cases (+3.8 % to +5.2 % in F1 and F3) is more than 10 times the 0.27 % trade cost. Its average case (+0.50 % unusual) is only 1.8 times that cost.
- **F7:** I also looked at weekday (deep falls on Sundays +9.18 %, t 3.89, only 15 cases; all regime bars on Tuesdays +2.28 %, t 3.29), coin, year and up days. Given how many groupings were read, none of these stands out enough beyond chance to build on, and the weekday cuts are off the brief's situation.

## Ideas
- `103-01.g1_three-day-scaled-fall-rebound` (from F1, F2, F6): In a choppy, agitated market, the larger a coin's fall over the past 3 days, measured against its own average absolute daily return over the past 20 days, the larger its rise over the next day. The rise grows fastest among the deepest multi-day falls.
- `103-01.g2_extended-slide-sharp-fall-rebound` (from F3, F4, F6): In a choppy, agitated market, after a sharp one-day fall measured against the coin's average absolute daily return over the past 20 days, the next day's rise is larger the deeper the coin's scaled fall over the past 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
