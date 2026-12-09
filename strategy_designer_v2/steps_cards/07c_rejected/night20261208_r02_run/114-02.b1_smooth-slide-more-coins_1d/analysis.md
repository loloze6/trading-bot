---
line: 7.c no effect
backtest: 114-02.b1_smooth-slide-more-coins_1d
idea tested: 114-02.b1_smooth-slide-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4621 USD
---
## Findings
- **F1:** The core claim of the brief, that a smoother path adds continuation beyond the size of the move, is absent: with the 28-day move's size held fixed, the slope of excess return on smoothness has a day-clustered t between -0.54 and +0.52 at the 7-, 14-, 21- and 28-day horizons, on falls and on rises alike (146 to 692 non-overlapping cases, 38 to 184 days).
- **F2:** Continuation itself is not graded either: the slope on the size of the 28-day move has t between -0.98 and +0.78 across the same four horizons and both sides. The combined rank of size times smoothness reaches at most t +1.35 (falls, 21 days, 146 cases on 38 days).
- **F3:** Jumpy falls do not continue less than smooth ones. Over 14 days, large smooth falls give -2.15 % excess (t -0.61, 129 cases) and large jumpy falls -2.94 % (t -0.66, 22 cases). Over 28 days, large jumpy rises give +16.95 % (t 1.25, 22 cases) against +1.24 % for large smooth rises (t 0.31, 132 cases).
- **F4:** The deepest and smoothest falls (decile 0: 28-day return -40.8 %, efficiency 0.39) are followed by a 14-day excess of -3.99 % with t only -0.70 on 62 cases. The four falling deciles are all negative (-1.1 % to -4.0 %) but are not ordered by score, which matches step 5's slope (t +0.17 on 1105 cases).
- **F5:** The sign changes with where the case sits, and no part is sure. Falls in falling agitated regimes give +5.76 % 14-day excess (t 1.13, 29 cases) against -4.65 % in falling calm (t -1.48, 64 cases). The continuation slope is t -1.18 in w1-w9 against +1.01 in w10-w18 (54 and 101 cases).
- **F6:** The one strong coin result is DOGE alone: -19.4 % 14-day excess after falls, t -4.17, on only 15 cases. No other coin's t is beyond 1.6 in size, and the years alternate in sign (2017 +5.3 %, 2018 -3.2 %, 2020 +1.6 %, 2021 -1.3 %).
- **F7:** The apparent reversal after strong 28-day rises (slope t -3.30 and -4.14 on raw returns) comes from outliers and does not hold:
- **F8:** What the fall cases do carry is a small move that is not graded by the score. Step 5 measured the unusual move at +1.60 % in the short's favour per 14-day case (t 2.00, 627 days). Against the coins' normal drift of -2.36 % in the short's direction, that leaves a total move of -0.75 %, -2.6 times the 0.30 % trade cost. The book ran a Sharpe of -0.42 and -17.7 % a year.

## Ideas
- No ideas: Smoothness adds no continuation beyond size at any horizon from 7 to 28 days, on either side (F1, F3), and the size of the move itself is not graded into continuation (F2, F4). The only non-zero readings are one coin, one regime slice or a few outliers that flip with the grid (F5–F7), so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
