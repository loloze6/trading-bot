---
line: 7.b inconclusive
backtest: 133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider_4h
idea tested: 133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4176 USD
---
## Findings
- **F1:** Step 5 did not fail on evidence against the idea. It failed on how the forecast is built. In this backtest's cases the forecast sits at its cap of 20 in 59.8 % of cases (median 20, 2600 cases). Cases exactly at the median are left out, so the "above the median" group is empty, and the supporting check returns None and fails. The main measure itself is +0.37 % per case with t 3.59 over 2220 days.
- **F2:** When the forecast is not capped, the grading the idea claims is there and is monotonic. On the raw distance above the prior 24h high plus the volume ratio (ranks summed), the winsorised excess 3-bar return rises across quintiles: -0.09 % (t -0.47), +0.32 %, +0.44 %, +0.62 %, +1.05 % (t 3.32, 329 days). The top half beats the bottom half by +0.66 %.
- **F3:** Distance carries more of the grading than volume. By breakout-distance quintile the excess return goes from -0.08 % (t -0.39) to +1.15 % (t 3.66, strength 0.35). By volume-ratio quintile it goes only from +0.14 % to +0.75 %, and it flattens between the top two quintiles (+0.74 %, +0.75 %).
- **F4:** The effect lives in rising markets and is absent in choppy ones. Excess 3-bar return, winsorised:
- **F5:** The effect is weaker in calm markets. Agitated: +0.79 % (t 3.54). Calm: +0.15 % (t 0.85).
- **F6:** The mean is carried by a skewed tail. Over the explored half, the overall excess return is +0.72 % (t 3.35, 1056 days), but the median case is -0.03 % and the largest single case is +320 %. Winsorised at 1 %/99 % it is still +0.51 % (t 4.05).
- **F7:** At the whole-test size the move barely covers a trade. The total move per case is +0.45 % against a 0.31 % cost (1.4 times). In rising markets the unusual move alone is +0.97 % per case, about three times the cost.

## Ideas
- `133-01.c1.g1.b1.b1.b1_rising-market-heavy-breakout-continuation` (from F1, F2, F3, F4, F7): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours, only while that bar's volume is heavy against the coin's bars of the previous five days, in a rising market. The rise is larger the farther above that high the bar closed, measured against the coin's usual bar range of the previous five days, and the heavier that volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
