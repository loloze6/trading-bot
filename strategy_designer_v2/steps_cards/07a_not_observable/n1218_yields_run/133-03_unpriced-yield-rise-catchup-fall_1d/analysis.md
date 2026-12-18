---
line: 7.a not observable
backtest: 133-03_unpriced-yield-rise-catchup-fall_1d
idea tested: 133-03_unpriced-yield-rise-catchup-fall
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3732 USD
---
## Findings
- **F1:** The idea was never tested because no position was ever taken: all 9,504 recorded bars on 10 coins were sent to the detector's "chop" slot, with 0 bars of non-zero forecast and 0 bars in a position, so step 5 found 0 cases on 0 days.
- **F2:** The config closes the situation on every bar because its veto compares the wrong number to 20. The engine's `standardise` turns the 20-day 2-year yield change into a z-score whose largest value is 4.51 (80 days at or above 2, 0 days at or above 20). The plan's own measure, the change over its prior 365-day mean absolute change times 10, reaches 20 or more on 166 days.
- **F3:** The situation is not rare on this data. Rebuilt with the plan's definition (yield measure at least 20 and the coin's 20-day return at least 0), the explore half alone gives 59 cases on 25 distinct days, above the plan's minimum of 30 cases and 10 days.
- **F4:** The yield situation, by the plan's measure, occurs on 17, 24, 37, 4, 0 and 84 days in 2016 to 2021, with none in 2020. Situation cells per coin are 16 for BTC, 16 for LTC, 12 for ZEC and 3 to 7 for each of the seven younger coins. More coins add cases but not independent days, since the signal is shared.
- **F5:** The outcome varies widely from case to case. On the 59 rebuilt cases the mean unusual 20-day move in the short direction is +4.2 %, with a case standard deviation of 31 % and a t of 0.76 (cases grouped by day). 38 of the 59 cases fall in 2021 on 13 days, and the yearly means swing from -31 % (2017) to +28 % (2018).
- **F6:** The size cannot yet be told from 0. If the +4.2 % mean held, a t of 2 would need roughly (2/0.76)² × 25 ≈ 170 distinct case days, which is far more than the 4 folds hold. The full A–D folds should still clear the plan's 30-case and 10-day minimum, so the idea can at least be observed.

## Ideas
- `133-03.a1_yield-rise-catch-up-all-coins` (from F1, F2, F3, F4, F5, F6): When the US 2-year Treasury yield has risen unusually over the past 20 days and the coin's own 20-day return has not yet fallen, the coin falls over the next 20 days. The fall is larger the larger the yield rise and the less the coin has already given back.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
