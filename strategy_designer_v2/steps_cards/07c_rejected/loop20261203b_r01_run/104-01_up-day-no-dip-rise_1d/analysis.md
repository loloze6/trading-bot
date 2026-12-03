---
line: 7.c no effect
backtest: 104-01_up-day-no-dip-rise_1d
idea tested: 104-01_up-day-no-dip-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4223 USD
---
## Findings
- **F1:** The tested effect is absent. The plan's top-minus-bottom third of the forecast gave -0.18 % at Welch t -0.24 over 561 cases. The size check gave an unusual move of +0.03 % per case (t 0.07 over 398 days), which is 0.1 times the 0.27 % cost of a trade, while the total move of +0.58 % is almost entirely the coins' normal drift.
- **F2:** The dip's sign changes with the horizon. On non-overlapping grid cases of up days in choppy agitated markets, shallow minus deep dips reads +3.8 % at 3 days (t 1.41, 130 cases). The same comparison reads -4.8 % at 5 days (t -1.33, 64 cases) and -4.3 % at 10 days (t -0.91, 40 cases). The Spearman correlation of dip with excess return goes from -0.13 to +0.16 to +0.21, so no horizon holds a graded effect.
- **F3:** The one-third grid at 3 days is carried by one coin. For XRP, shallow-dip up days led deep-dip ones by +20.0 % against -12.5 %. For BTC the order is reversed: shallow -3.6 % and deep -2.1 %, with mid at +3.0 %. ETH and LTC also have shallow below deep (-0.6 % vs +2.3 %, -0.6 % vs +1.7 %), so the pooled spread is not a market-wide pattern.
- **F4:** The close location does not carry the opposite effect either. Among up days in the regime, high minus low close location gives excess returns of -1.96 at 1 day (371 cases) and -0.55 at 3 days (130 cases) in Welch t. A high close leans slightly worse, but neither is beyond 2.
- **F5:** Up days in the regime have no edge as a group. Their mean excess return is +1.18 % at 3 days (t 0.92 over 89 days) and -2.83 % at 10 days (t -1.49 over 28 days). Down days earn as much or more: +1.09 % at 1 day (t 2.12 over 221 days) and +0.31 % at 3 days (t 0.26).
- **F6:** Outside the regime, the idea's shape points the right way but stays below 2 and is small. Shallow minus deep dips on up days reads +0.37 % against -0.92 % at 3 days (t 1.90, 987 cases). That is off the brief's regime, and about 1.3 % of spread against an 9.3 % usual 3-day move.

## Ideas
- No ideas: In choppy agitated markets the depth of an up day's early dip predicts nothing graded or consistent at any horizon from 1 to 10 days (F1, F2), and neither close location nor up days as a group give an effect on the theme (F3–F5), so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
