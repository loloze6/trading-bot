---
line: 7.g patterns
backtest: 098-01_big-rise-high-close-giveback_1d
idea tested: 098-01_big-rise-high-close-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4094 USD
---
## Findings
- **F1:** In rising calm (933 coin-days, 18 % of all coin-days), the day's close location (where the close sits in the day's range) has a negative slope against the next 2 days' return minus drift on the 0,2,4 grid: beta -0.038, day-clustered t -2.72, 458 cases on 268 days, Spearman -0.17. On the offset grid (positions 1,3,5) the slope reverses to +0.014 (t +1.09, 457 cases). So the gradient depends on which grid is used, and it is not a stable effect.
- **F2:** Where there is a gradient on the main grid, it comes from rebounds after low closes on down days, not from give-backs after strong closes. Down days closing in the low third gain +1.96 % over 2 days beyond drift (t 2.40, 72 cases). Up days closing in the high third, the tested situation, give back only -0.47 % (t -1.20, 159 cases).
- **F3:** Inside the high-close half alone (close location above 0.5), there is no grading toward a larger give-back as the close nears the high: beta -0.025, clustered t -1.14, 250 cases on 165 days.
- **F4:** The rise against the 30-day swing does not grade a give-back. Its top fifth (1.70 standard deviations) is followed by -0.17 % beyond drift over 2 days (t -0.28), and its slope is t -1.65. The strategy's own forecast has the wrong sign against later returns (t +1.89 where a fall was bet). This matches step 5's t of +0.06 and the book's Sharpe of -1.42.
- **F5:** No other angle stands out once the number of angles looked at is counted. Angles checked over 2 and 5 days: 5- and 20-day scaled returns, distance to the 20-day high, gap to the 20-day mean, short-to-long volatility ratio, range width, up-streak length, upper wick, body, and weekday. Each has |t| at or under 2.9 with no offset-grid check, or is one bin among many (Sunday -1.66 %, t -2.30, one of 7 weekdays; the 5-day top fifth of the 20-day-mean gap +3.05 %, t 2.45, which points the long way anyway).
- **F6:** Per case, the tested idea's move is smaller than a trade's cost. The total move is -0.04 % against a 0.30 % cost (-0.1 times the cost). The unusual move is +0.24 % (t 0.98), on the wrong side for a short. No short-side pattern found in rising calm comes near covering that cost with a t that survives a change of grid.

## Ideas
- No ideas: In rising calm, short side, nothing stands out from chance after this many angles. The one strong-looking gradient (close location, t -2.72) reverses on the offset grid (t +1.09) and comes from low-close rebounds, a long-side effect outside this box, not from strong-close give-backs (-0.47 %, t -1.20). Angles looked at: close location, scaled rise, its product with close location, multi-day stretch, distance from highs and means, volatility ratio, range, streaks, wicks, body and weekday, over 1, 2, 3 and 5 days, by coin and by window.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
