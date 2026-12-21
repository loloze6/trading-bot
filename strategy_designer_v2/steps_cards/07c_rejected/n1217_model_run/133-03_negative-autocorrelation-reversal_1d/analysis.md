---
line: 7.c no effect
backtest: 133-03_negative-autocorrelation-reversal_1d
idea tested: 133-03_negative-autocorrelation-reversal
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5803 USD
---
## Findings
- **F1:** When the coin's 60-day lag-one autocorrelation is negative, the next day does not reverse the last day's move: the mean reversal over the coin's drift is -0.016 % (t -0.13, 3930 cases on 1022 days). It is no better in the most negative fifth of the coefficient (mean ρ -0.27: +0.07 %, t 0.35), and it does not grow with the last move's size (quartiles of |z| from smallest to largest: -0.07 %, +0.01 %, +0.02 %, -0.03 %).
- **F2:** The fitted coefficient does not persist. Across 90 coin-windows, the lag-one autocorrelation of a window's first half has correlation -0.04 (t -0.36) with the second half's. The second half averages -0.070 after a negative first half and -0.082 after a positive one, so the brief's own condition for a real effect fails.
- **F3:** The market did the opposite of the theory. The next-day reversal shows after a positive coefficient: +0.37 % (t 1.42, 1445 cases on 673 days), positive in 83 % of the windows and on 8 of 10 coins. After a negative coefficient it is -0.016 % (F1). After a positive coefficient the reversal over 2 and 3 days is +0.69 % (t 1.50) and +0.97 % (t 1.44).
- **F4:** The reversal after a positive coefficient grows with the last day's move in usual moves. By |z| quartile it is +0.22 %, -0.11 %, +0.49 % and +0.88 % (t 1.39 in the largest quartile). It shows on both sides: +0.49 % long after a down day and +0.27 % short after an up day.
- **F5:** The reversal after a positive coefficient lives in a falling market: +0.76 % (t 2.23, 349 cases on 198 days). It is +0.26 % (t 0.35) in choppy and +0.32 % (t 0.98) in rising markets, and -0.24 % (t -0.55) in agitated markets against +0.48 % (t 1.54) in calm ones.
- **F6:** Over all coefficients, the next-day reversal tracks the trend: +0.22 % in falling (t 1.31; by |z| tercile -0.07 %, +0.29 %, +0.43 %), +0.21 % in choppy (graded by |z|: t 1.75) and -0.04 % in rising markets. Graded by the coefficient alone, the positive-coefficient reversal is not monotonic: +0.71 % in the middle tercile against +0.54 % in the highest.
- **F7:** The tested idea's move is +0.08 % per case against a trade cost of 0.28 % (0.3 times the cost). The positive-coefficient reversal, at +0.37 % a day overall and +0.76 % in a falling market, is larger than that cost.

## Ideas
- `133-03.c1_positive-autocorrelation-falling-reversal` (from F2, F3, F4, F5, F7): In a falling market, when a coin's rolling 60-day lag-one autocorrelation of daily returns is positive, the next day moves against the last day's direction. The reversal grows with the size of the last day's move relative to the coin's 60-day usual daily move.
- `133-03.c2_positive-autocorrelation-next-day-reversal` (from F2, F3, F4, F7): When a coin's rolling 60-day lag-one autocorrelation of daily returns is positive, the next day moves against the last day's direction. The reversal grows with the size of the last day's move relative to the coin's 60-day usual daily move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
