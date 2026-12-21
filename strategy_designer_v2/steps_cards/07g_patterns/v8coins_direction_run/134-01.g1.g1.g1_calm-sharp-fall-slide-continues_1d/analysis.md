---
line: 7.g patterns
backtest: 134-01.g1.g1.g1_calm-sharp-fall-slide-continues_1d
idea tested: 134-01.g1.g1.g1_calm-sharp-fall-slide-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4525 USD
---
## Findings
- **F1:** The tested effect lives only in a falling calm market. There, a sharp one-day fall (at least 2 usual daily moves) followed by two more days of sliding has a 10-day excess return of -10.9 % (18 cases on 13 days, t -2.70, 83 % negative). A sharp fall that rebounded has -0.03 % (19 cases, t -0.02). In choppy calm the slid cases show -3.7 % (t -0.79, 4 cases) and in rising calm -1.8 % (t -0.35, 5 cases), neither distinguishable from 0.
- **F2:** Inside a falling calm market, the forward move is graded by how far the coin slid. By terciles of the slide, from deepest to rebound, the 10-day excess is -11.4 % (t -3.47, 12 cases on 9 days, mean slide -1.25 usual moves), then -5.4 % (t -1.63), then +0.4 % (t 0.24). The Spearman correlation between the slide and the 10-day excess is 0.57 there, against 0.014 for the tested forecast over all calm cases.
- **F3:** The book earns where F1 places the effect. Of its 230 bars in a position, the 158 in a falling trend carry a summed gain of +0.688. The 52 rising bars carry +0.040 and the 20 choppy bars -0.025.
- **F4:** Across all calm cases, the deepest quartile of sharp-fall cases had a 10-day excess of -10.4 % (t -2.32, mean slide -1.37). The rebound quartile had +3.1 % (t 1.12). The calm average is pulled toward zero by choppy and rising cases that show no grading.
- **F5:** In calm markets a two-day slide without a sharp fall before it is also followed by a fall, which contradicts the brief's third claim. Calm bars with no sharp fall two days earlier and a 2-day slide below -1.5 usual moves had a 10-day excess of -4.4 % (190 bars, 113 days, t -3.30). On the non-overlapping grid, the deepest slide quartile shows -5.2 % (45 cases, 25 days, t -2.68), while the other quartiles sit between -2.1 % and +0.03 % (t -0.90 to 0.02).
- **F6:** Compared with F5, the sharp fall roughly doubles the later fall: -10.9 % (F1) against -4.4 % to -5.2 %. On the grid, every calm trend is already below the coin's drift (choppy -2.9 %, falling -1.8 %, rising -3.2 %, all with |t| < 1.6), so part of any calm short is the calm regime's own drift.

## Ideas
- `134-01.g1.g1.g1.g1_falling-calm-failed-rebound-slide` (from F1, F2, F3, F4): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.
- `134-01.g1.g1.g1.g2_calm-two-day-slide-continues` (from F5, F6): In a calm market, the further a coin's close has fallen over the last two days, measured in usual daily moves, the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
