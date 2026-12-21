---
line: 7.g patterns
backtest: 133-03.c1.g1_calm-broad-fall-continues_1d
idea tested: 133-03.c1.g1_calm-broad-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4509 USD
---
## Findings
- **F1:** The tested effect is absent in the calm market. On the 5 recorded coins, calm coin-days where most other coins moved with the coin show no continuation over 5 days: falls -0.89 % (t -0.80, 53 cases, 18 days) and rises -2.44 % (t -1.22, 70 cases, 22 days). This matches step 5's size of +0.06 % (t 0.12), set against a trade cost of 0.33 %.
- **F2:** The brief's contrast is not in the 12-coin panel rebuilt from LTC's record. Lone falls continue by -0.05 % (t -0.03, 62 cases), broad falls by +2.55 % (t 1.67, 244 cases, 42 days), lone rises by -0.56 % (t -0.18), and broad rises by +0.88 % (t 0.40, 319 cases).
- **F3:** The grading by breadth is flat in every split. The slope of size-scaled continuation on the share of coins moving with the coin is +0.21 for falls (t 0.98) and -0.10 for rises (t -0.39). By regime it is +0.30 agitated (t 0.93), -0.26 calm (t -1.00), +0.35 rising (t 1.05), +0.16 falling (t 0.66) and -0.08 choppy (t -0.26).
- **F4:** A coin's own move against the others' mean (idiosyncratic) predicts nothing. Its regression slope on the excess 5-day return is 0.045 (t 0.59), and the market's 3-day move gives -0.007 (t -0.11). The extreme quintiles of the relative move give -1.81 % (t -1.19) and +1.58 % (t 0.57).
- **F5:** Some single cells reach |t| about 2 to 2.8, but none survive the number of cells read (about 60 across the three rounds).
- **F6:** The book's daily returns show no weekday or year pattern beyond noise. Weekday means run from -13.6 to +9.4 bps, and year means from -10.0 to +15.2 bps, while the book loses -12.9 % a year with a Sharpe of -0.20.

## Ideas
- No ideas: Across direction, breadth, size, regime, trend, the idiosyncratic move, weekday and year, no pattern stands out from chance. The few cells near t 2 are isolated among about 60 read, are contradicted by the wider 12-coin panel, or repeat a book already held.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
