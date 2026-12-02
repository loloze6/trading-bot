# Box rules tested across time: option A (earns in every box) and option B (trades only in its earning boxes)

Date: 2026-12-02 (operator, in conversation). Readings of finished records (the 122 candidates of v7, their common
records); no backtest, no model call; nothing published. Scripts: `box_rules_time_test/` (run with the pinned venv
from a checkout of the working branch after the merge of the register, 2026-12-02).

## Purpose
Today's variants chose rules on all 32 windows and judged them on the same windows. Question: does a rule read on
2016-2021 (windows 1 to 18) still help on 2022 onwards (windows 19 to 32)?
- Option A: a candidate must earn (mean return of its positions above 0) in every box rule 1 places it in.
- Option B: each strategy trades only in the boxes where it earned; approximation: its return on a coin-day outside
  them is set to 0 (trades not re-simulated); box = the coin's regime at the previous close (unknown as its own box)
  x the side held; a box not seen before 2022 is left as it is.
Base: "proven real" (a candidate step 5 confirmed on its common record; 101 of 122), rules 1 to 5 as in force.

## Expected outcomes (written before the 2022+ numbers)
| # | Outcome | Meaning |
|---|---|---|
| T1 | The rule read on 2016-2021 still beats the base on most windows from 2022 | the rule carries across time |
| T2 | It does not | its whole-period gain was chosen on the answers |

## Reading (2022 onwards, 14 windows, 1,690 days)
| Variant | Sharpe | Yearly | Worst fall | Yearly at a 20 % fall | Beats the base in, of 14 |
|---|---|---|---|---|---|
| Proven real (base) | 1.29 | +9.3 % | 7.0 % | +28.9 % | - |
| Option B, boxes chosen on 2016-2021 | 1.19 | +8.4 % | 7.4 % | +24.1 % | 3 (T2) |
| Option A, every box read on the whole period (not a fair test: it saw 2022+) | 1.46 | +11.1 % | 6.3 % | +38.3 % | 14 |
| **Option A, every box read on 2016-2021** | **1.37** | **+12.0 %** | **6.5 %** | **+40.4 %** | **10 (luck: 9 %)** |
Option A on 2016-2021 admits 84 of the 101 (89 on the whole period).

## Step back
- B fails across time: a box where a strategy lost before 2022 does not predict where it loses after; tailoring each
  strategy to its past boxes removes good days with the bad. B stays out of the portfolio step (as decided: a
  strategy restricted to some regimes is a new idea for the research line).
- A holds across time, smaller than its whole-period number: every headline measure better on 2022+, 10 of 14
  windows (not beyond the noise by the window count alone). The rule as built reads all data available when a version
  is built (no lookahead); this test only shows its gain is not just chosen on the answers. Rule 2 (every box) kept.
