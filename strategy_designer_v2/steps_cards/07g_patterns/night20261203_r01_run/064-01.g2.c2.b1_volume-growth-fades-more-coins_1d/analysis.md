---
line: 7.g patterns
backtest: 064-01.g2.c2.b1_volume-growth-fades-more-coins_1d
idea tested: 064-01.g2.c2.b1_volume-growth-fades-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3959 USD
---
## Findings
- **F1:** In rising agitated markets the coins drift up, which works against a short: the next-day coin return over 1,404 regime coin-days averaged +0.30 % (t 1.80). On the days the book was short, the coin rose more, +0.43 % over 583 coin-days, than on its long days, +0.22 % over 803.
- **F2:** The tested pattern goes the brief's way, shrunk volume before larger rises, but it cannot be told from chance.
- **F3:** The volume effect is specific to rising agitated markets, as the brief says. In rising calm markets the same measure gave a mean t of -0.02 (h5), -0.46 (h10) and -0.11 (h20), and its sign is not stable across offsets (40 %, 20 % and 40 % of offsets positive).
- **F4:** Nearness to the 20-day high is the most stable pattern in rising agitated markets, but it is weak and it is already held.
- **F5:** Short-term momentum and volatility do not stand out once the cases of one day are taken together. In rising agitated markets:
- **F6:** The only pattern near t 2 is off the box: in rising calm markets, higher 20-day volatility was followed by lower excess returns over 10 and 20 days (mean t -2.28 and -2.00, negative on 100 % of offsets). Across about 36 regime, feature and horizon combinations, one result near -2 is what chance alone would give.

## Ideas
- No ideas: Across 6 features, 3 horizons and 2 regimes (about 36 combinations, each over every grid offset with the cases of one day taken together), nothing in rising agitated markets on the short side stood out from chance. The volume pattern stayed near t -1.2 (F2), the only stable short-side pattern is already held (F4), and the regime's upward drift itself works against shorts (F1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
