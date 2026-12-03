---
line: 7.b inconclusive
backtest: 094-01.g1_rising-agitated-quiet-bar-fade_4h
idea tested: 094-01.g1_rising-agitated-quiet-bar-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3739 USD
---
## Findings
- **F1:** The quiet-bar lag does not deepen as the bar narrows. On the explore half's in-regime 6-bar grid, compression quintiles from widest to quietest give short-direction unusual moves of -0.33 %, -0.21 %, +0.63 %, -0.39 % and +0.12 % (t -0.47, -0.43, 1.32, -1.02, 0.38; 247 to 253 cases each). The same holds at 12, 18 and 36 bars, where the quietest quintile is -0.12 %, -0.09 % and -0.32 %. Step 5's own slope on |forecast| is also negative (-0.000128), so the brief's second falsifier holds.
- **F2:** Narrow bars in the regime are not followed by a lag on the explore half at any horizon. The unusual short move is +0.10 % at 6 bars, +0.14 % at 12, +0.06 % at 18 and -0.10 % at 36 (t 0.37, 0.37, 0.14, -0.15; 790 cases on 522 days). This is about 0.02 of the coin's usual 4.86 % move, far below the 0.23 % cost of a trade.
- **F3:** Moving the 6-bar grid does not change this. All six grid offsets give near-zero means, from +0.03 % to +0.29 % (t 0.13 to 0.99, 706 to 925 cases), so the step-5 t of 1.26 is not a sampling artefact that more grid would sharpen.
- **F4:** The small positive part is not stable in any one place.
- **F5:** Narrow bars that closed up do no better as they get quieter, against the brief's claim that the close's direction does not matter. At grid offset 0 they show +0.56 % (t 1.67, 376 cases) against -0.35 % (t -1.06, 410) for down closes. But that gain sits entirely in the mildest tercile, +1.70 % (t 2.69), while the quietest is -0.13 %. At grid offset 3 the pattern reverses: up-close mildest -0.40 %, bars closing near their low +0.92 % (t 1.73). So no subset gives a graded, consistent lag.
- **F6:** Wide bars show no fade signal for the short side either. Bars wider than their 14-day average are followed by short-direction moves of -0.26 % to -1.68 % over 6 to 36 bars (t -0.56 to -1.48, 467 cases). The book lost: Sharpe -1.31, -11.9 bps a day in a position.

## Ideas
- No ideas: The theme's effect is not in the data. Narrow 4-hour bars in rising agitated markets are followed by next-day moves indistinguishable from the coin's drift (F2, F3). The lag does not grow as the bar narrows (F1). The few positive pockets change sign across coins, years, windows and grid offsets (F4, F5), so neither more coins nor a narrower condition would turn this into a graded short.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
