---
line: 7.c no effect
backtest: 102-02_close-far-above-low_1d
idea tested: 102-02_close-far-above-low
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4255 USD
---
## Findings
- **F1:** Inside choppy calm the signals carry no lift: the tested cases show an unusual 3-day move of -0.07 % (t -0.16, 435 days, 671 cases), and on the explore windows every choppy-calm day together has an excess return a little below the coin's drift at every horizon (1 day -0.19 % t -0.73, 3 days -0.31 % t -0.35, 5 days -1.00 % t -0.84; 372, 122 and 73 days).
- **F2:** The close's place in the day's range, which is what the test graded, does not sort the next days in choppy calm: by quintile of that place the 3-day excess runs -0.99 %, +0.79 %, -1.11 %, -0.20 %, -0.19 %, every t under 1.1, and the top two quintiles are no better than the bottom one.
- **F3:** The shadow's length against the coin's usual swing does sort the next days, but only at its long end. By quintile of the lower shadow over the past 60-day daily standard deviation, the 2-day excess is -0.09 %, -0.87 %, -0.89 %, -0.90 %, then +1.88 % (t 1.51, 34 days), and the 5-day excess is +0.55 %, -1.67 %, -1.25 %, -3.36 %, then +3.09 % (t 1.57, 13 days, total move +4.59 %).
- **F4:** Measured against the 20-day average true range, the shadow shows the same picture: the middle quintiles lose (the third quintile -6.25 % over 5 days, t -2.25), while the longest fifth gains +0.81 % over 1 day (t 1.60) and +2.74 % over 5 days (t 1.40, total +4.15 %).
- **F5:** The rise therefore shows over 2 to 5 days rather than the plan's 3. The slope of the excess on the shadow's length is positive at every horizon (1 day t 1.27, 2 days t 0.83, 3 days t 0.84, 5 days t 1.23, Spearman 0.12 at 5 days), and the 3-day grid sits in the dip between those horizons (top-fifth 3-day excess -0.23 %, t -0.19).
- **F6:** The longest shadows pay most when the coin had risen over the prior 5 days: their 5-day excess is +4.92 % (t 2.29, 9 days, 11 cases) after a 5-day rise, against -0.26 % (t -0.07, 6 days) after a 5-day fall. Their 2-day excess is alike on both sides (+2.17 % against +1.55 %).
- **F7:** The gain of the longest shadows is thin and uneven. Over 1 day it is positive on 4 of 5 coins but on no coin with a t above 0.65, and by year it is +1.27 % in 2020 (t 1.40) against -0.77 % in 2019 and -0.62 % in 2021.
- **F8:** A trade costs 0.35 %, against a total move per tested case of +0.25 % (0.7 times the cost). The longest-shadow fifth over 5 days moves about +4.2 % to +4.6 % in total, more than ten times the cost, so only a longer-horizon idea on the longest shadows could cover the cost.

## Ideas
- `102-02.c1_long-shadow-five-day-rise` (from F2, F3, F4, F5, F8): In a choppy, calm market, a day whose lower shadow (from the lower of its open and close down to its low) is long against the coin's usual daily swing over the past 60 days is followed by a rise over the next 5 days; the longer the shadow against that usual swing, the larger the rise.
- `102-02.c2_shadow-after-up-move-rises` (from F3, F6, F8): In a choppy, calm market, a day with a lower shadow long against the coin's usual daily swing, coming after a rise over the prior 5 days, is followed by a rise over the next 5 days; the longer the shadow against the usual swing, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
