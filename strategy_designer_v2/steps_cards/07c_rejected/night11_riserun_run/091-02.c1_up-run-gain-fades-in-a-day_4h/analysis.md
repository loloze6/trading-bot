---
line: 7.c no effect
backtest: 091-02.c1_up-run-gain-fades-in-a-day_4h
idea tested: 091-02.c1_up-run-gain-fades-in-a-day
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4049 USD
---
## Findings
- **F1:** On the explore half (w1 to w18), the effect is there in the falling profile at the plan's one-day horizon. The 6-bar excess return falls with the run's gain in usual moves: slope -0.0031, day-clustered t -2.37 on 837 grid cases. The slope on |forecast| is -0.00075 (t -2.29). Over all windows, the verdict's slope is +0.0000548 with t +0.36 on 3749 cases. So the remaining windows must point the other way strongly enough to cancel this.
- **F2:** Over all windows, the market did the opposite of the short. Per case, the unusual move is +0.16 % over 6 bars (t 1.55, 2131 days, 7817 cases), a strength of only 0.023 of the usual 5.34 % move. The total move of -0.12 % in the short's favour comes from the coin's normal drift (-0.28 %). It is 0.5 times the 0.24 % trade cost, and the book lost -16.3 % a year (Sharpe -0.53).
- **F3:** Even on the explore half, the fall sits almost entirely in the largest runs, not in a graded slope:
- **F4:** The explore-half effect fades through time:
- **F5:** No market profile carries the effect on the explore half:
- **F6:** Other measures of the run do not rescue the idea:
- **F7:** Outside the falling profile, rising runs carry no fade. In the rising profile the excess return after a rising bar is +0.29 % over 6 bars (t 0.95), and in the choppy profile -0.34 % (t -1.37).

## Ideas
- No ideas: The theme's fade after up runs in falling coins shows only in the largest runs of the earlier windows (2018-2019, F3, F4). It reverses over the full sample to a small rise against the short (+0.16 %, strength 0.023, F2). It sits in no profile, run length or horizon that a short-only trader could act on (F5, F6), so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
