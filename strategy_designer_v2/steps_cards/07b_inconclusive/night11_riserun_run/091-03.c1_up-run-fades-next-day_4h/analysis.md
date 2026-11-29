---
line: 7.b inconclusive
backtest: 091-03.c1_up-run-fades-next-day_4h
idea tested: 091-03.c1_up-run-fades-next-day
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4500 USD
---
## Findings
- **F1:** Step 5's main measure is on the predicted side and clears its bar: a mean unusual short move of +0.35 % over 6 bars, t 3.03, from 5562 cases on 1830 days. The idea failed only on its grading check, because runs of 3 or more bars fell no more than 2-bar runs (difference -0.08 %, Welch t -0.33).
- **F2:** Run length does not grade the fall in a falling market. On non-overlapping 6-bar cells, runs of 2 bars are followed by +1.51 % (t 3.01, n 199), but runs of 3 give only +0.39 % (t 0.54, n 106) and runs of 4 give +0.57 % (t 0.77, n 47).
- **F3:** The size of the run's gain does grade the fall. Among runs of 2 or more bars in a falling market, the quartiles of the run's total gain are followed by +1.10 %, -0.07 %, +1.08 % and +2.16 %. The top quartile (mean gain 9.6 %) has t 2.90, a strength of 0.32, 94 cases and 63 days. Over all runs of one bar or more, the Spearman correlation of run gain with the next day's unusual short move is 0.099 (p 0.004, n 837).
- **F4:** Once the gain is held, more bars weaken the effect rather than strengthen it. In runs above the median gain, the next day's unusual short move is +2.39 % after 2 bars (t 2.97, n 76), +1.28 % after 3 bars (t 1.18) and +0.94 % after 4 or more bars (t 1.09).
- **F5:** The fade belongs to unbroken runs and not to any rise of the same size, as the brief's third falsifier asks. In the top tercile of positive 6-bar gains in a falling market, unbroken runs are followed by +2.15 % (t 3.05, n 120), while rises with down bars mixed in are followed by -0.04 % (t -0.09, n 188).
- **F6:** The large-gain fade holds across the coins and years with enough cases.
- **F7:** Outside a falling market there is no fade. Runs of 2 bars are followed by -0.71 % (t -1.43) and runs of 3 bars by -0.32 %.

## Ideas
- `091-03.c1.b1_large-unbroken-rise-fades` (from F1, F3, F4, F5, F6, F7): In a falling market, the larger the total gain of the unbroken run of rising 4-hour bars that ends at a bar, the larger the coin's fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
