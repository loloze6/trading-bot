---
line: 7.g patterns
backtest: 133-06.c1_deep-low-funding-rebounds_1d
idea tested: 133-06.c1_deep-low-funding-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5554 USD
---
## Findings
- **F1:** Low short-term volatility was followed by better returns, and the pattern holds in every explore window. Over the next 3 days, coin-days in the lowest fifth of each coin's 20-day daily-return volatility beat the coin's normal drift by +1.73 % (t 2.21, 234 cases, 71 days); the highest fifth lagged it by -1.61 % (t -1.21). At 7 days, the per-coin volatility rank has a slope of -0.58 usual moves (t -2.02, 480 cases on 60 days), and the slope is negative in all four explore windows (w15 -0.60, w16 -0.47, w17 -1.15, w18 -0.43).
- **F2:** The same negative 7-day volatility slope shows up across regimes and coins, so it is not one market's effect. It is -0.76 / -0.56 / -0.40 in falling / rising / choppy trends. It is -0.74 (t -2.30) in agitated and -0.87 (t -2.17) in calm markets. It is negative on 8 of the 9 coins with enough cases (LTC t -2.56, ZEC t -2.77, BCH t -2.02).
- **F3:** The effect is tied to the last few weeks' swing, not the longer one. Ranked on 60-day volatility, the slope weakens to -0.11 (t -0.50) at 3 days and -0.21 (t -0.69) at 7 days. Volatility relative to its own 120-day level gives a non-monotone quintile pattern (+0.75 %, +0.37 %, +0.61 %, -1.36 %, -0.29 %).
- **F4:** The low-volatility rebound is strongest when the coin's trend is falling. There, the quietest fifth beat the drift by +2.68 % over 3 days (t 2.79, 104 cases, 40 days). This compares with +1.12 % (t 0.94) in choppy and +0.84 % (t 0.67) in rising trends.
- **F5:** Funding itself told nothing about the next 3 days, so the brief's theme is not in these bars. Excess 3-day returns by quintile of funding's z-score against its 60-day past ran +0.19 %, +2.12 %, -0.01 %, -1.07 %, +1.23 %, all with |t| ≤ 1.85 and no order. By the funding gap's z-score they ran +0.92 %, +1.10 %, -0.46 %, -0.21 %, -0.44 %, all |t| < 1. Per-coin correlations of funding z with the excess return ranged from -0.13 to +0.13 with mixed signs. Days with negative funding gave +1.81 % (t 1.11, 67 cases).
- **F6:** The book earned almost nothing and its rare positions lost. It was in a position on 13.7 % of 483 days and made a mean of 0.33 bps a day, +1.6 % in total. The 28 grid cases held in a position averaged -1.63 % excess over 3 days (t -1.47). The step-5 size, +0.23 % unusual move per case against a 0.33 % trade cost, cannot pay.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-06.c1.g1_quiet-coins-outrun-loud-ones` (from F1, F2, F3): The quieter a coin has been over the past 20 days, compared with its own usual swing, the more it rises over the next 7 days beyond its normal drift. The more agitated its last 20 days, the more it falls behind.
- `133-06.c1.g2_quiet-downtrend-coin-rebounds` (from F1, F4): In a falling market, the quieter a coin's last 20 days have been, compared with its own usual swing, the more it rises over the next 3 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
