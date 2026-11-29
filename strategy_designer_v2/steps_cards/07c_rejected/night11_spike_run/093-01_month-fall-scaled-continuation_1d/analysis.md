---
line: 7.c no effect
backtest: 093-01_month-fall-scaled-continuation_1d
idea tested: 093-01_month-fall-scaled-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3688 USD
---
## Findings
- **F1:** The linear test failed because the response to a monthly fall is not linear in its depth; it is a hump. Falls of 1.5 to 8 usual moves continued, and the deepest falls bounced.
- **F2:** Within a monthly fall, the continuation depends on whether the last 5 days also fell, and it is graded by how much they fell.
- **F3:** The forecast the test traded did not grade the fall. It was standardised against its own past 60 values, and its buckets show no order: -0.93 %, -0.24 %, -1.13 %, +0.40 % and -0.81 % from the strongest to the weakest forecast. None has |t_day| above 1.32.
- **F4:** The continuation in moderate falls points the same way in every market type, but no group reaches a t of 2.
- **F5:** The deep-collapse rebound rests on few cases, so it is suggestive only.

## Ideas
- `093-01.c1_monthly-slide-falling-week` (from F2, F1, F4): When a coin's 30-day return is negative, the more it fell over its last 5 days, the more its price falls over the next 5 days.
- `093-01.c2_deep-collapse-rebounds` (from F1, F5): The more a coin's 30-day return is negative, measured in its own usual daily moves, the more its price rises over the next 10 days, among collapses so deep that they reach many times the coin's usual monthly move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
