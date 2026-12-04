---
line: 7.g patterns
backtest: 103-01.b1_wide-range-day-more-coins_1d
idea tested: 103-01.b1_wide-range-day-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3700 USD
---
## Findings
- **F1:** The tested idea has no effect in this data. On the 203 in-regime grid cases (rising agitated, 5-day non-overlapping grid), the day's range against its 20-day mean range has a Spearman correlation of -0.05 (OLS t -0.26) with the 5-day excess return. Its quintile means are not ordered: +1.9 %, +1.7 %, -2.0 %, -2.0 %, +1.4 %. This agrees with step 5's slope t of 0.80 and unusual move of +0.07 % (t 0.09).
- **F2:** The brief's own refutation condition holds. Wide down days (forecast above 0, close below the prior close; 109 cases) average -2.5 % excess over 5 days. So a wide day that closes down does not carry the uptrend on.
- **F3:** The book is carried by its tails, not by a steady edge. Over 813 active coin-days the daily returns sum to +1.47. The top 5 % of days sum to +3.90 and the bottom 5 % to -3.15. Calmar is 0.50, below the 0.75 bar.
- **F4:** The strongest pattern was a short scaled rise continuing in rising agitated markets, and it does not stand out. The 5-day return over 20-day volatility has OLS t of 1.79, 1.35, 2.15, 0.59 and 1.32 on the five grid offsets. Its bottom tercile averages -3.3 % (t -1.80, 62 cases) against +2.1 % in the top tercile. By coin, the top tercile is not consistently the best.
- **F5:** Lower recent volatility inside the agitated regime looked better, but it does not hold. On grid offset 0 the low tercile of 20-day volatility gives +3.1 % (t 1.82) and the high tercile -3.7 % (t -1.84), with OLS t -1.75. On offsets 1 to 4 the t is -0.03, -0.19, -0.61 and -0.96, and the low-volatility tercile is negative for ZEC and XRP.
- **F6:** No calendar or coin pattern stood out. Weekday means range from -4.2 % to +5.0 % on 25 to 35 cases each. By year, in-regime excess means range from -2.0 % to +3.4 %. The other features tested (close location, 1-day return, gap, volume ratio, 20-day return, distance from the 20-day high) all have |OLS t| of 1.41 or less.

## Ideas
- No ideas: Across about fifteen angles, the closest to a pattern is a 5-day volatility-scaled rise continuing (F4). It does not stand out above chance for that many looks (t above 2 on one grid offset of five), and it repeats the rising-market scaled-continuation ideas the regime map already holds (038-02, 103-02.d1.e2). The wide-day theme itself is absent (F1, F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
