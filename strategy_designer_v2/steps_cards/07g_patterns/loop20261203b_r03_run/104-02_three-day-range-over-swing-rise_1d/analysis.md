---
line: 7.g patterns
backtest: 104-02_three-day-range-over-swing-rise_1d
idea tested: 104-02_three-day-range-over-swing-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3457 USD
---
## Findings
- **F1:** In the explore half the idea's own measure is weak: on the 5-day grid inside rising agitated bars (49 cases, 3 coins), the widest third of the 3-day range over 20-day swing beat the narrowest by 4.3 points of excess return with Welch t 1.42, and across the five possible grid offsets the top-minus-bottom difference ran +0.027, +0.047, +0.022, −0.037, +0.037 with t from −0.85 to 1.46. None reaches 2.
- **F2:** At one day the 3-day range says nothing about the next day's return in rising agitated bars, whether the last 3 days closed up (n=299, Spearman rho 0.006, p 0.92) or down (n=217, rho 0.046, p 0.50).
- **F3:** Once the 3-day return, the 3-day close location and the distance from the 20-day high are in the same regression, the range adds nothing of its own (t −0.07 for the 3-day range, −0.15 for the 1-day range; 49 cases). The single-day range is no stronger than the 3-day one (tercile t 0.79 against 1.42).
- **F4:** The book's higher gain in the widest-range third (0.32 % a day against 0.17 % in the narrowest third) comes from a larger position (allocation 0.50 against 0.21), not from better following days. The next-day coin return is lower there (0.46 % against 0.72 %).
- **F5:** The other variables I looked at do not hold up across grid offsets either.
- **F6:** Weekday groups (4 to 9 cases each) and coin groups (ETH +3.8 %, XMR +2.8 %, XRP +5.6 % excess over 5 days, 14 to 18 cases each) are too thin and too even to show a pattern.

## Ideas
- No ideas: Across about nine variables, three horizons and every grid offset, on only 49 to 101 independent rising-agitated cases from three coins, no pattern stands out from chance. The few t near 2 (the 3-day return, nearness to the 20-day high) appear on one grid offset and vanish or turn negative on the others.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
