---
line: 7.c no effect
backtest: 050-01.b1.b1.b1_calm-downtrend-falls-more-coins_1d
idea tested: 050-01.b1.b1.b1_calm-downtrend-falls-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4187 USD
---
## Findings
- **F1:** Over the explore windows, on the plan's own cases (forecast below 0, 5-bar grid, falling calm) the short-signed unusual 5-day move is +4.13 % on 33 cases, and 94 % of those cases have a 7-day scaled fall of at least one usual weekly swing. The gain sits almost entirely in two windows: w8 (+5.2 %, 11 cases) and w9 (+6.1 %, 12 cases). The other windows are near zero or negative: w3 −0.2 %, w18 −0.8 %, w12 +1.9 %. So the step-5 t of 0.29 on 94 independent cases reflects one episode, not a steady effect.
- **F2:** By year (overlapping bars, for information only), large 7-day falls in falling calm carried on strongly only in 2018: short-signed +5.7 % over 97 bars, against +2.8 % for the other bars. In 2019 they reversed, −1.7 % over 25 bars. The effect is a single-period event.
- **F3:** The 7-day lookback separates large falls from the rest only weakly. Over 5 days, large falls give +4.7 % (31 cases) against +0.9 % (125 cases), Welch t 2.07. Averaged over every grid offset the t is only 1.47, and its lowest offset t is 0.45.
- **F4:** A 3-day fall of at least one usual 3-day swing does separate, and does so better. Over 5 days it gives +8.2 % short-signed (24 cases) against +0.5 % for the rest (132 cases), Welch t 3.47. A 14-day lookback separates nothing: +1.4 % against +1.8 %, t −0.18.
- **F5:** Within falls of at least half a usual weekly swing, the size of the 7-day fall does not grade the 5-day carry-on: Spearman rho −0.09, p 0.50, 54 cases. This fails the idea's own "the larger the fall, the further it carries".
- **F6:** The market in falling calm drifts down by itself. Over all falling-calm grid bars the 5-day unusual move (long sign) is −1.69 %, t −2.35, 156 cases. Part of what the short earns is this regime drift, not the scaled fall.
- **F7:** Shorter horizons do no worse than the plan's 5 days. Averaged over grid offsets, large 7-day falls give a short-signed +2.7 % over 3 days (t 1.69, about 45 cases) against +3.7 % over 5 days (t 1.47, about 27 cases). Every horizon tested gives a t between 1.4 and 1.7, so none is clearly better.

## Ideas
- `050-01.b1.b1.b1.c1_calm-downtrend-sharp-fall-continuation` (from F4, F3, F5): In a falling, calm market, a coin whose fall over the last 3 days is large against its 30-day daily-return swing keeps falling over the next 5 days, and the further fall grows with how many units of its usual 3-day swing the fall spans.
- `050-01.b1.b1.b1.c2_calm-downtrend-weekly-fall-shorter` (from F7, F3, F1): In a falling, calm market, a coin whose fall over the last 7 days is large against its 30-day daily-return swing keeps falling over the next 3 days, and the further fall grows with how many units of its usual weekly swing the 7-day fall spans.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
