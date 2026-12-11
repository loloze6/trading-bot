---
line: 7.b inconclusive
backtest: 126-02.e3_single-heavy-up-day-continues_1d
idea tested: 126-02.e3_single-heavy-up-day-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.3663 USD
---
## Findings
- **F1:** Step 5's result is on the side the idea predicts but short of the bar: the mean unusual 5-day move is +2.79 % per case with t 1.80 on 107 case-days (117 cases). The record holds only 9 of its 12 coins, and rising calm covers just 11 % of the coins' days, so the cases are few.
- **F2:** On the explore half, heavy up days in rising calm (volume ratio of 2 or more, first per 5-day cell) give a mean unusual 5-day move of +0.82 % with t 0.39 and a median of -0.64 % on 42 cases. Ordinary up days give +1.51 % with t 1.21 on 171 cases. The edge over ordinary up days does not show on this half.
- **F3:** A few cases carry the gain. The five largest heavy-day moves sum to 3.75 times the total of all 42. Without them the mean is -2.57 %.
- **F4:** The effect sits in one coin and one period. ETH has 14 cases at +8.45 % (t 1.71), and 2017 has 9 cases at +13.5 % (t 2.02; window w4 at +25.3 %). LTC has 5 cases at -9.22 % (t -4.15), and 2021 has 6 cases at -5.56 % (t -2.02).
- **F5:** Inside the heavy days the move is not graded by volume, and the correlation runs the wrong way (Spearman -0.17, p 0.27). Ratio 2 to 2.5 gives +3.72 % (21 cases); 2.5 to 3 gives -3.75 % (11); above 4 gives -0.78 % (4).
- **F6:** Across all rising calm up days, the move rises with volume below the 2x line. A ratio under 0.8 gives -1.45 % (96 cases, t -1.55); 0.8 to 1.2 gives +2.23 %; 1.2 to 1.6 gives +3.00 %; 1.6 to 2 gives +23.2 % (10 cases, median +4.32 %). The graded effect the brief claims may exist, but too few cases rest on any one part of the data to tell it from noise.

## Ideas
- `126-02.e3.b1_heavy-up-day-continuation-more-coins` (from F1, F3, F4, F6): In a rising, calm market, the heavier a single up day's volume against the coin's own 30-day average volume, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
