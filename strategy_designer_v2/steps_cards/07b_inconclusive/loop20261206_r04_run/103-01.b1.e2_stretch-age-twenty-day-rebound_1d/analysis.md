---
line: 7.b inconclusive
backtest: 103-01.b1.e2_stretch-age-twenty-day-rebound_1d
idea tested: 103-01.b1.e2_stretch-age-twenty-day-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3738 USD
---
## Findings
- **F1:** Step 5's regressor barely grades the stretch's age, because the standardised, clipped forecast sits at its cap. On the 79 five-day grid cases in the regime, its median and 25th percentile are both 20, its mean is 18.67 and its standard deviation 3.94. So the step-5 slope (-0.00025, t -0.05, 76 cases on 37 days) is close to a slope on a constant.
- **F2:** Counted directly as days in the current falling, agitated stretch, the age does grade the move.
- **F3:** The age slope is clearest at the shorter horizons and weakest at the plan's 20 days.
- **F4:** The age effect is not depth or recent fall in disguise.
- **F5:** The evidence is thin and concentrated.

## Ideas
- `103-01.b1.e2.b1_stretch-age-ten-day-rebound` (from F1, F2, F3, F4): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 10 days.
- `103-01.b1.e2.b2_stretch-age-five-day-rebound` (from F2, F3, F4, F5): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
