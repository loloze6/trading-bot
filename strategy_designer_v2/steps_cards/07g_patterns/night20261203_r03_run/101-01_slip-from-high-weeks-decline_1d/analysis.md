---
line: 7.g patterns
backtest: 101-01_slip-from-high-weeks-decline_1d
idea tested: 101-01_slip-from-high-weeks-decline
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4086 USD
---
## Findings
- **F1:** In rising calm bars, the ratio of a coin's 10-day volatility to its 90-day volatility predicts lower returns after removing drift, and the sign holds on every grid offset: day-clustered slopes have t -2.27 and -2.86 at 10 days (67 and 59 cases, 38 and 34 days) and t -3.03 and -2.49 at 20 days (33 and 24 cases, 20 and 15 days), then fade to t -1.04 and -0.54 on the last two 20-day offsets.
- **F2:** The effect is graded across the quartiles of the 30-day/90-day volatility ratio over all 20-day offsets: excess 20-day returns of +14.4 %, +0.6 %, -11.1 % and -6.1 % for ratios of 0.69, 0.84, 0.95 and 1.15 (28 to 29 cases each); the raw 20-day return falls from +18.4 % to -6.8 % and -0.5 %.
- **F3:** The above-median volatility-ratio half does worse at 10 days in 4 of 5 coins (ETH -5.8 % vs +7.8 %, XMR -8.9 % vs +5.0 %, ZEC -2.2 % vs +15.7 %, BTC +1.0 % vs +2.1 %; ADA reverses on few cases), in 3 of 4 years (2021 reverses), and by a median of -3.8 % across 6 windows.
- **F4:** The volatility ratio is nearly independent of the tested slip (correlation -0.12), while the change in 30-day volatility over 20 days carries the same sign (correlation 0.73 with the ratio; t -2.41 at the 20-day horizon on offset 0).
- **F5:** The tested slip points the idea's way, deeper slips followed by lower excess returns, but not reliably: 20-day day-clustered t of 1.13, 2.38, 3.78 and 1.68 across the four offsets (28 to 38 cases, 15 to 23 days), with the deepest tercile at -5.2 % excess against +4.3 % for the shallowest.
- **F6:** The short book loses for one main reason: in rising calm, coins drift up strongly, with a mean raw 20-day forward return on the grid of +11.6 % for BTC and +7.1 % for ETH. Its mean position of -1.20 earns negative gains in 2016, 2019 and 2020, and the total move per case (-4.43 %) is 15 times the 0.30 % cost, so cost is not what binds.
- **F7:** Other angles stood out from chance only on the long side or not at all:

## Ideas
- `101-01.g2_peak-slip-shortfall-ten-days` (from F5, F6): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the more it falls below its normal drift over the next 10 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `101-01.g1_calm-uptrend-swings-waking-fade` (from F1, F2, F3, F4, F6): In a rising, calm market, the more a coin's swings over the past 10 days have widened against its swings over the past 90 days, the more it falls below its normal drift over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
