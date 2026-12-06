---
line: 7.e profitable but not proven
backtest: 103-02.d1_wide-day-in-intact-uptrend_1d
idea tested: 103-02.d1_wide-day-in-intact-uptrend
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4215 USD
---
## Findings
- **F1:** The book's gain rests on one window. On its 285 regime days it earned a mean 19.5 bps a day, with a t of only 1.76. The window sums were w14 +0.16, w15 +0.08, w16 +1.33 and w17 −0.34, so w16 alone carries more than the whole book. Holding the coins in w16 summed +3.56. 2021 gave +0.99 and 2020 gave +0.24. The 10 best days make 97 % of the summed daily returns.
- **F2:** About 8.6 of the 19.5 bps a day is the market's own rise, as the workflow measures it, and 10.8 bps is timing. The timing is whether the book is in the coin or not. Regime days in a position were followed by a next-day return of +0.55 % (t 1.66, 458 coin-days). Regime days out of a position were followed by −0.55 % (127 coin-days).
- **F3:** Over the plan's 5-day horizon the day's width against the 20-day swing is not graded. On the non-overlapping grid of rising agitated bars, the excess return was +0.72 % in the bottom third, +1.95 % in the middle and +1.32 % in the top third (Welch t 0.22, Spearman 0.08, 101 cases). Over 10 days it was the same (t 0.24, 50 cases).
- **F4:** Over a 3-day horizon the width is graded. The excess return rises from −1.20 % in the bottom third to +0.85 % in the middle and +3.59 % in the top third (Welch t 2.34, Spearman 0.21, 170 cases). The top-third move is about 11 times the 0.32 % cost of a trade.
- **F5:** What separates the gain is the coin's 20-day return, the plan's situation filter. Over 5 days:
- **F6:** The brief's "either way" does not hold over 5 days.

## Ideas
- `103-02.d1.e1_wide-day-three-day-rise` (from F3, F4): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days.
- `103-02.d1.e2_agitated-uptrend-twenty-day-strength` (from F2, F5, F1): In a rising, agitated market, the larger the coin's 20-day return is against the standard deviation of its daily returns over the past 20 days, the larger its rise over the next 5 to 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
