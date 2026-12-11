---
line: 7.c no effect
backtest: 040-02.g1_falling-agitated-fall-rebound_1d
idea tested: 040-02.g1_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4276 USD
---
## Findings
- **F1:** On the explore half's falling-agitated down days, the next-day excess return grows with the size of the fall once the fall is measured against the coin's 90-day daily swing: slope 0.0198, t 2.00 (115 cases, 76 days). The same fall in plain percent gives only t 1.24 (185 cases, 120 days), so the plan's percent measure was the weaker form of the same reversal.
- **F2:** Split into quartiles of the fall divided by the 90-day swing, the next-day excess return rises with the fall:
- **F3:** The sharpest sixth of all falling-agitated days (mean day return −5.7 %) is followed by a +1.47 % next-day excess, t 2.60, 61 % up days (66 cases). The next sixth (−1.9 %) gives −0.39 %. The rebound is concentrated in the large falls.
- **F4:** The large falls (top third of fall divided by 90-day swing) are followed by a positive next-day excess on every coin and in every year with enough cases:
- **F5:** The reversal is spent within one day: measured against the 90-day swing, the fall does not grade the second day's excess return (slope t 0.22 against 2.00 for the first day).
- **F6:** The graded reversal is steepest in falling agitated markets (slope 0.0198, t 2.00). It is flatter in falling calm markets (0.0056, t 1.04) and in agitated markets that are not falling (0.0071, t 1.24), as the brief's argument about stretched liquidity providers predicts.
- **F7:** The strategy's own standardised forecast (the fall divided by its 60-day spread) also grades the next-day excess on the explore half: slope t 2.32 (185 cases, 120 days). The full test's slope t of 0.09 on 1379 cases therefore leaves the effect fragile, and it must hold on the check half.

## Ideas
- `040-02.g1.c1_swing-scaled-fall-next-day-rebound` (from F1, F2, F3, F4, F5, F6, F7): In a falling, agitated market, the larger a coin's one-day fall measured against its usual daily swing over the past 90 days, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
