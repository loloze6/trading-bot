---
line: 7.g patterns
backtest: 100-01_scaled-fall-weeks-decline_1d
idea tested: 100-01_scaled-fall-weeks-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4451 USD
---
## Findings
- **F1:** Inside rising calm, the size of a one-day fall in 30-day usual moves predicts nothing over the following weeks. The Spearman correlation of the day's z-score with the short-side unusual move is 0.07 at 20 days (p 0.69, 38 cases) and -0.17 at 10 days (p 0.13, 77 cases). The step 5 verdict agrees: unusual move -1.66 %, t -0.55, 119 days, slope t -1.02.
- **F2:** Over 3 days, the largest falls are followed by a rebound, not a slide. The lowest quintile of the day's z-score (mean -1.28) has a short-side unusual move of -2.4 % (t -2.55, 52 cases). That rebound fits the brief's "brief rebound first", but no decline follows at 10 or 20 days.
- **F3:** Inside rising calm, a 10-day swing that is high against the 60-day swing is followed by a graded underperformance, at every horizon. Each coin's own percentile of this ratio correlates with the short-side unusual move at rho 0.20 over 5 days (p 0.023, 136 cases), 0.36 over 10 days (p 0.003, 67 cases) and 0.53 over 20 days (p 0.0014, 33 cases). The top tercile earns the short side +9.4 % over 20 days (t 2.23, cases of one day summed, 7 days); the bottom tercile loses it -17.0 % (t -1.35).
- **F4:** The level of volatility points the same way. The 30-day swing's within-coin percentile correlates with the short-side 20-day unusual move at rho 0.29 (p 0.07, 38 cases) and the 10-day one at rho 0.28 (p 0.015, 77 cases). The quietest quintile is followed by an above-drift rise: short-side -21.7 % over 20 days (t -3.18, 8 cases) and -1.7 % over 3 days (t -3.50, 52 cases).
- **F5:** The book of the tested idea loses on its regime days. Its Sharpe is -1.43 and its yearly return -82 % over 3.77 years, with a mean of -37.8 bps a day in a position. BTC and ETH carry most of the loss: -0.70 % a day over 430 days and -0.35 % a day over 388 days. The per-case unusual move of -1.66 % is the wrong sign, so no cost (0.30 % a trade) is even reached.
- **F6:** The other angles show nothing that stands out once the number of looks is counted. These were the 5- and 20-day return in usual moves, the distance from the 20-day high, the range width, volume, the 60-day stretch, the 40-day return, the age of the regime and the weekday. Every rank correlation had |rho| ≤ 0.24 and p ≥ 0.06, and the one weekday result (Friday, 3-day short-side -2.6 %, t -1.96) is a single cell among 7.

## Ideas
- `100-01.g1_calm-uptrend-swing-awakening-fade` (from F3, F4, F1): In a rising, calm market, the more a coin's last 10 days of daily swings exceed its 60-day usual swing, the more the coin falls behind its normal drift over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
