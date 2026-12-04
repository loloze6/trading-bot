---
line: 7.g patterns
backtest: 104-01.b1_wide-three-day-range-more-coins_1d
idea tested: 104-01.b1_wide-three-day-range-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3969 USD
---
## Findings
- **F1:** The tested ratio does not grade the 5-day move in the rising agitated regime: on the 5-day grid its clustered slope t is 0.70 for the raw 3-day range ratio, 168 cases on 103 days. Its quintile excess returns run +2.99 %, +1.99 %, +2.04 %, −0.35 %, +3.30 %, a flat and non-monotone profile with a top-minus-bottom t of 0.09. At 10 days the slope turns negative: mean t over offsets −0.76, min −1.99.
- **F2:** The recorded forecast itself has a 5-day clustered slope t of −0.00, Spearman −0.02, on 203 cases over 126 days. Its Spearman stays between −0.03 and +0.05 on all five grid offsets.
- **F3:** What a wide 3-day range does is widen both tails of the book, not lift its mean. The book's worst decile of in-regime gains (mean −4.19 %) and its best decile (+4.76 %) carry nearly the same 3-day range ratio, 2.77 and 2.74, and the same forecast, 13.0 and 13.3. The middle deciles sit near 1.36 to 1.40.
- **F4:** The best-looking alternative, the 3-day return, reached a clustered t of 2.13 on one grid offset only. Its mean t over the 5 offsets is 0.92, ranging −0.32 to 2.14. Its Spearman by year flips sign: −0.44 in 2018 on 15 cases, +0.35 in 2021 on 95 cases. On LTC, the coin with most cases, it is 0.01.
- **F5:** Nearness to the 20-day high, scaled by the usual daily range, is positive on every offset and horizon. Its mean t is 1.19, 1.17 and 1.09 at 3, 5 and 10 days, and its maximum is 2.01. It never stands out from chance. It is also the "nearness to high in a rising market" effect the map already holds (034-01, 034-01.b1).
- **F6:** Weekday effects on the in-regime next-day return are within chance for 7 groups tested: Monday +1.15 % (t 1.95), Thursday +0.94 % (t 1.94), Saturday −0.45 % (t −0.95), each on about 150 bars.

## Ideas
- No ideas: I looked at 13 bar features at 3, 5 and 10 days across all grid offsets, plus weekdays, years, coins and the book's best and worst days. No pattern stood out from chance after that many angles: the best (F4, F5) are offset-dependent or already held by the map. The tested range stretch only scales exposure into both tails (F3) without grading the move (F1, F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
