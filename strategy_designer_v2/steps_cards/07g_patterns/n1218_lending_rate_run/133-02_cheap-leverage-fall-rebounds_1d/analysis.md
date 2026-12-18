---
line: 7.g patterns
backtest: 133-02_cheap-leverage-fall-rebounds_1d
idea tested: 133-02_cheap-leverage-fall-rebounds
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6054 USD
---
## Findings
- **F1:** Across all 1,839 non-overlapping 5-day cases (315 days), the excess 5-day return rises with the 3-day return scaled by 20-day volatility (beta 0.071, t 1.51), but the slope is clear in only one regime: falling calm (beta 0.173, t 2.18, 268 cases over 98 days, correlation 0.24). Every other regime's slope has |t| under 1.5, and the slope is near zero or negative in choppy agitated (-0.039) and falling agitated (-0.058).
- **F2:** Falling calm is the one regime whose cases end below the coin's normal drift: mean excess 5-day return -2.56 %, strength -0.174, t -2.49, 251 cases over 90 days. Its bottom quintile of scaled 3-day return (the deepest falls) does worse still: -3.90 %, strength -0.30, 68 cases, t -1.42.
- **F3:** In falling calm, the cases after a 3-day fall end below drift in both halves of the explore period: -4.15 % in w4-w11 (strength -0.33, 82 cases) and -3.23 % in w12-w18 (strength -0.22, 55 cases). That is about ten times the 0.33 % a round-trip trade cost here. After a 3-day rise the result flips between halves (-1.29 % against +1.90 %), so only the fall side holds.
- **F4:** The tested idea's situation does not rebound. Cases where the forecast was on (cheap rate and a 3-day fall) end -1.26 % below drift (t -1.26, 734 cases, 203 days), against +1.15 % when it was off. Among falls, the excess return does not grow as the rate falls further below its 90-day mean (slope -0.050, t -0.37, 794 cases). Within each rate quintile, falls do no better than rises (for example quintile 0: -0.77 % against -0.01 %; quintile 4: -1.93 % against -1.72 %). So the brief's effect is not in these bars.
- **F5:** Splitting by the rate's level does not cleanly separate continuation from rebound. The momentum slope on the scaled 3-day return is 0.123 (t 1.82, 1,152 cases) when the rate is under its 90-day mean and 0.020 (t 0.36, 501 cases) when it is above. On falls alone the gap shrinks to 0.069 (t 0.43) against 0.022 (t 0.16).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-02.g1_calm-downtrend-short-fall-continues` (from F1, F2, F3): In a falling, calm market, a coin that has fallen over its last 3 days keeps falling over the next 5 days. The deeper its 3-day fall relative to its usual daily swing, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
