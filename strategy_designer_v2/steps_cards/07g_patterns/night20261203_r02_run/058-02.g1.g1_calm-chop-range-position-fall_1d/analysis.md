---
line: 7.g patterns
backtest: 058-02.g1.g1_calm-chop-range-position-fall_1d
idea tested: 058-02.g1.g1_calm-chop-range-position-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4310 USD
---
## Findings
- **F1:** In choppy calm bars, the coin's 5-day return net of its normal drift rose with the close's raw place in its 20-day range: Spearman 0.21 (p 0.053, 82 grid cases), and the slope t was 2.58, 2.48, 2.59, 2.39 and 1.03 on the five possible 5-day grids (mean t 2.22). This is the tested idea's direction, but it is measured unweighted and on the raw position.
- **F2:** That slope does not hold inside a coin's own period. Of the 11 coin-windows with at least 15 choppy calm bars, the correlation between the place in the range and the next 5 days' move was negative in 7, from -0.36 to -0.74 (ADA w18, BTC w10, LTC w3, LTC w14, XMR w13, XMR w18, and BTC w18 at about 0). It was positive in only 4, from +0.14 to +0.24. So the pooled slope comes from differences between periods: some windows sit low in their range and fall, others do not. It does not come from the close's place within a period.
- **F3:** Choppy calm bars as a whole fell more than the coins' normal drift, by 0.14 to 0.24 of a usual 5-day move on every grid (t -1.53 to -2.26, 77 to 84 cases). Every coin's mean is negative, from -2.1 % to -8.2 % per 5 days. This is a regime condition, not a graded situation, and the tested short book's gain mostly reflects it.
- **F4:** Within choppy calm bars, the next 5 days' move was not graded by any of these:
- **F5:** The book's worst decile of days (-5.2 %) came when the coin rose 5.8 % while the book held a deep short (allocation -0.81, place in the range -0.68). Its best decile (+4.9 %) came when the coin fell 5.9 % under the same deep short (-0.78, -0.60). Gains and losses are symmetric, so nothing in the prior state separates them.

## Ideas
- No ideas: The only graded pattern that cleared t 2 (F1) is the tested idea itself, already found to have no effect. Across about 30 angles it reverses inside 7 of 11 coin-windows (F2), the regime's own underperformance (F3) is a condition and not a graded situation, and no other variable, weekday or move size stood out (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
