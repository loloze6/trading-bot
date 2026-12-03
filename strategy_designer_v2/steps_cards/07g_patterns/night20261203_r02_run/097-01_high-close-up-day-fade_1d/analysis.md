---
line: 7.g patterns
backtest: 097-01_high-close-up-day-fade_1d
idea tested: 097-01_high-close-up-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4143 USD
---
## Findings
- **F1:** In choppy calm bars, the day's close-to-close return measured in the coin's usual daily swings (20-day standard deviation) predicts the 2-day short-direction move beyond drift (244 grid cases, 229 with a value, 176 days). Spearman rho is 0.203 (p 0.002). Across the quintiles the move is -0.09, 0.07, 0.17, 0.10 and 0.37 of a usual 2-day move. The top quintile minus the bottom has a Welch t of 2.57. The top quintile alone has a t of 2.83 with same-day cases pooled; the bottom quintile's t is -0.52.
- **F2:** Where the day closes in its range also grades the later fall in choppy calm bars. Over all choppy calm days, rho is 0.174 (p 0.007), and the top quintile reaches 0.43 of a usual move (t 2.67). Over up days only, rho is 0.226 (p 0.013), and the upper shadow mirrors it at rho -0.227 (p 0.012).
- **F3:** The brief's compounding does not show. Up days split at the median of rise size and of close location give 0.07 (small rise, low close, n 43), 0.55 (small rise, high close, n 18), 0.11 (big rise, low close, n 18) and 0.37 (big rise, high close, n 42). The close's height matters, but a big rise does not add to it.
- **F4:** On down days in choppy calm, neither measure grades anything: day-return rho is 0.05 (p 0.60) and close-location rho is -0.02 (p 0.81). The effect lives on the rise side only.
- **F5:** The choppy calm regime itself carries a short-side drift. The mean 2-day short excess is +0.90 % (t 1.93, 176 days). It is positive on all 4 coins shown, and on 7 of the 9 windows with cases.
- **F6:** The other angles I looked at do not stand out after about 33 tests:

## Ideas
- `097-01.g1_choppy-calm-rise-size-fade` (from F1, F4, F5): In a choppy, calm market, the larger a day's rise from the previous close, measured against the coin's usual daily swing, the larger the coin's fall over the next 2 days.
- `097-01.g2_raw-close-height-fade` (from F2, F3, F4): In a choppy, calm market, an up day that closes higher in its own range, measured on the raw range with no smoothing, is followed by a larger fall over the next 2 days. The shorter its upper shadow as a share of the range, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
