---
line: 7.b inconclusive
backtest: 133-06_one-day-underrun-bounces-back_1d
idea tested: 133-06_one-day-underrun-bounces-back
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4038 USD
---
## Findings
- **F1:** The idea's effect shows only on days when the other coins fell on average. There the forecast's slope on the coin's demeaned 2-day return is 0.00161 (t 3.22, day-clustered, 1,962 cases on 462 days; against the others' 2-day return, t 2.50). On days the group rose it is 0.00021 (t 0.67, 2,368 cases on 500 days; t -0.49 against the others). The lag-times-down-day interaction, measured on all cases together, has t 2.98 (4,330 cases).
- **F2:** On group-down days the effect is graded by the group's own fall. The slope of the demeaned 2-day return on the lag is 0.44 (t 2.64, 654 cases) when the others fell most (mean -8.2 %), 0.22 (t 2.01) when they fell moderately (mean -2.9 %), and 0.07 (t 0.58) when they fell slightly (mean -0.9 %).
- **F3:** Most of the gain sits in the largest laggards on group-down days. The top lag quintile (mean gap 3.8 %) shows a demeaned 2-day return of +2.89 % and +1.61 % against the other coins; the middle three quintiles range from -0.67 % to +0.36 %.
- **F4:** Pooled over every day, the step-5 result is on the predicted side but short of the bar (slope 0.000194, t 1.76, 7,855 cases with forecast > 0 on 1,689 days). The size is tiny: an unusual move of +0.08 % per case (t 0.55), 0.011 of the coin's usual 7.59 % move. The total move of +0.34 % only equals the 0.34 % cost of one trade.
- **F5:** The pattern is not uniform across time. On group-down days the slope is positive in every year from 2017 to 2021 (0.11 to 0.33), but it is strong only in windows w10–w18 (t 3.51, 1,550 cases) and absent in w1–w9 (t 0.39, 412 cases). On the full sample at 1 and 2 days, the lag alone (without the plan's standardisation) is not significant (t 0.77 at 2 days).
- **F6:** On group-down days the effect is positive on 9 of 10 coins (slopes 0.09 to 0.63) and appears in both agitation states (agitated t 3.34, calm t 1.99). So it is a market-day effect rather than one coin's or one regime's.

## Ideas
- `133-06.b1_underrun-bounce-wider-market` (from F4, F6): A coin whose one-day return drops further below the average one-day return of the other coins in its market rises over the next 2 days, and the larger that one-day drop under the group, the larger the rise.
- `133-06.b2_underrun-bounce-on-market-falls` (from F1, F2, F3, F6): A coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell, rises over the next 2 days. The larger that drop under the group and the larger the other coins' own one-day fall, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
