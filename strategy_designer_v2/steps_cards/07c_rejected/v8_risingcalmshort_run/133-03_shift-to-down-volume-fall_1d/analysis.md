---
line: 7.c no effect
backtest: 133-03_shift-to-down-volume-fall_1d
idea tested: 133-03_shift-to-down-volume-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.7220 USD
---
## Findings
- **F1:** In rising calm, the tested signal has no usable edge on the short side. Recomputed, the 5-day down-volume share minus the share of the 20 days before has a correlation of -0.094 (t -1.91, 413 grid cases) with the next 2-day excess return. But by quintile the excess is not graded: +0.37 %, +1.30 %, +0.16 %, -1.45 % (t -2.74) and +0.003 % from smallest to largest shift. The largest shifts, which carry the biggest shorts, were followed by nothing (step 5: +0.229 % position-weighted, t 0.87 over 452 days; size -0.02 %, strength -0.001).
- **F2:** The market kept rising after the signal instead of falling. In rising calm the coins' raw 2-day return averaged +0.53 % (excess +0.08 %), so the short's total move per case was -0.29 %, about one trade's cost (0.30 %). The book lost -29.0 % a year (Sharpe -0.90, Sharpe minus holding's -1.82).
- **F3:** Measured over longer horizons, what predicts the move is how little volume trades on down days, which is the long side, not the short one. With the 10-day down-volume share over the next 10 days (93 cases), the lowest quartile (mean share 0.25) gave +6.64 % excess. The other three quartiles gave +0.79 %, -0.94 % and -0.57 %. A short on the top half earned +0.76 % excess, t 0.31.
- **F4:** The same holds at 20 days. The 20-day share's graded relation (correlation -0.34, t 2.05 over 24 days, 41 cases) also comes from the low end. A short on its top half earned -0.90 % excess (t -0.14) while the raw 20-day return there was +7.0 %.
- **F5:** At the 5-day horizon the pattern repeats. Only the lowest quintile of the 5-day down-volume share stands out (+6.82 % excess, t 2.30, 33 cases); the top two quintiles are -0.32 % and +0.28 %.
- **F6:** The down-volume share mostly restates recent price momentum. It correlates -0.65 with the 10-day return, and neither survives the other in a regression of the 10-day excess return (share t -1.23, 10-day return t 0.51).
- **F7:** Momentum, not distribution, is what continues. The strongest 10-day risers in rising calm went on to rise +6.3 % raw over 10 days and +15.7 % over 20 days. Shorting them lost -4.2 % (t -1.36) and -11.7 % (t -2.01) in excess.
- **F8:** The weak edge is not one robust effect. By coin, XRP's low-share cases alone gave +38 % excess over 10 days. By window the top-half excess changes sign, from -16.6 % (w13) to +18.3 % (w2), and the shift's link to the 2-day return is absent in every other regime (correlations -0.09 to +0.28, mostly |t| under 1.4).

## Ideas
- No ideas: In rising calm markets, a shift of volume onto down days, at any horizon from 2 to 20 days and as a shift or as a level, is not followed by falls a short could earn. The only graded effect is that volume concentrated on up days precedes further rises, which is a long effect outside this research's short side (F1, F3, F4, F7).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
