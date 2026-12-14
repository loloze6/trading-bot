---
line: 7.b inconclusive
backtest: 132-02_heavy-volume-rally-fades-more_1d
idea tested: 132-02_heavy-volume-rally-fades-more
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4086 USD
---
## Findings
- **F1:** Step 5's result is on the idea's side but too weak to tell from zero. The unusual 3-day short-side move is +1.16 % (t 1.04, 54 cases on 48 days). The supporting check went the wrong way: the heavy-volume half minus the light-volume half is -0.46 %.
- **F2:** On the explore half, the record's own short signals (22 cases) show no consistent sign across horizons. The unusual short-side move is +1.38 % at 1 day (t 1.37), -0.35 % at 3 days (t -0.16), +2.69 % at 5 days (t 1.00), -1.54 % at 7 days (t -0.54) and -1.87 % at 10 days (t -0.63). The effect flips sign with the horizon rather than growing.
- **F3:** Rebuilding every 2-standard-deviation rally in choppy agitated bars (24 cases at 3 days) gives the same mixed picture. The 3-day move is -0.96 % (t -0.46), and the 7- and 10-day moves are -2.81 % and -3.54 % (hit rates 41 % and 27 %). The rally tends to carry on, not fade.
- **F4:** Across all regimes (282 cases at 3 days), sharp rallies are followed by further rises beyond drift. The unusual short-side move is -2.59 % over 7 days (t -2.13, 238 cases) and -2.85 % over 10 days (t -2.01, 218 cases). This is the side the brief says would make the theory wrong.
- **F5:** Volume does not grade the fade. The Spearman correlation between the volume ratio and the 3-day short-side move is 0.02 (and -0.10 at 5 days). The 3-day move by volume tercile is -0.11 % (light), -1.73 % (mid) and +0.40 % (heavy). The heavy half of the record's signals beats the light half at 3 days (+1.55 % against -0.97 %) but loses at 5 days (+1.08 % against +4.70 %).
- **F6:** The effect is not held by one part of the data either:

## Ideas
- No ideas: The theme's effect is not in the data. Sharp rallies in choppy agitated markets do not fade at any horizon consistently (F2, F3) and lean toward further rises (F4). Heavier volume does not make the fade larger (F1, F5). No coin, period or side carries a clear effect to narrow to (F6). With the volume grading going the wrong way, more data would not turn this into a confirmation.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
