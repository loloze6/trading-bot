---
line: 7.c no effect
backtest: 041-01.b1_agitated-fall-swing-scaled-bounce_1d
idea tested: 041-01.b1_agitated-fall-swing-scaled-bounce
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3909 USD
---
## Findings
- **F1:** In the explore half's falling agitated bars, down days do bounce the next day, and the bounce grows with the fall. By quartile of the fall against the 30-day swing, the next-day excess return runs from +1.03 % (t 0.75, 29 days, mean z -0.10) to +1.94 % (t 2.15, 25 days, hit 73 %, mean z -1.09). The Spearman correlation of z with the next-day excess is -0.17 (p 0.03). The step-5 verdict on all windows is +0.02 % per case (t 0.09, 419 days), so the effect seen here is not carried by the check half, or is drowned there.
- **F2:** The book trades mostly where there is nothing to catch. The forecast is positive on 100 % of down days, so the bottom half of falls (mean z -0.10 and -0.29) still gets positions. Those bars earn +1.03 % and +0.31 % (t 0.75 and 0.59), and the book sits in a position on 68 % of regime days. Its total move per case (+0.12 %) is 0.4 times the 0.33 % cost of a trade.
- **F3:** The bounce after the sharpest falls lasts beyond one day, contrary to the brief's "spent after one day".
- **F4:** The close's place in the day's range grades the next-day move in falling agitated markets.
- **F5:** Up days do not give back, so the "both directions" half of the brief is absent. By quartile of the rise, the next-day excess is -0.70 %, +0.76 %, +0.43 %, -0.59 % (all |t| < 1.2). The largest rises even lead the 5-day return, +5.30 % (t 2.09, 16 cases).
- **F6:** The sharp-fall bounce is uneven across windows.

## Ideas
- `041-01.b1.c1_swing-scaled-fall-two-day-bounce` (from F1, F2, F3): In a falling, agitated market, the larger a one-day fall against the coin's 30-day standard deviation of daily returns, the larger the rise over the next two days.
- `041-01.b1.c2_low-close-sharp-fall-bounce` (from F1, F4, F2): In a falling, agitated market, the larger a one-day fall against the coin's 30-day standard deviation of daily returns and the nearer the day closes to its low, the larger the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
