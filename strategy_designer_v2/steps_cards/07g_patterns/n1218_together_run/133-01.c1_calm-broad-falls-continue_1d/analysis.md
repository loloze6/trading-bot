---
line: 7.g patterns
backtest: 133-01.c1_calm-broad-falls-continue_1d
idea tested: 133-01.c1_calm-broad-falls-continue
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4222 USD
---
## Findings
- **F1:** The tested idea has no effect in this sample: in calm markets, after a broad 3-day fall (more than 84 % of the other coins with it), the coin's 5-day excess return in the direction of the fall is +0.69 % (t 0.68, 105 days, 234 cases). This matches step 5's size of +0.06 % (strength 0.004, t 0.12), well under the 0.33 % cost of a trade.
- **F2:** Across all regimes, the brief's contrast does not show as a grade. The day-clustered slope of the 5-day continuation (in units of the coin's usual move) on the share of coins moving with the coin is +0.33 with t 1.50 (345 cases, 97 days). It is +0.52 (t 1.56) for falls and +0.13 (t 0.44) for rises, and the sign is the opposite of the brief's claim that broad moves revert.
- **F3:** Lone falls (at most half the other coins down) do not continue in any steady way. Their rebound in units of the coin's usual move is -0.38 in 2020 (t -4.71, 13 days) and +0.20 in 2021 (t 0.52, 17 days). The slope on the size of the fall is +1.12 (t 1.39, 37 cases).
- **F4:** The one cell above t 2 is coins moving with 67–84 % of the others, which continue by +5.0 % over 5 days (t 2.28, 25 days, 70 cases). Its neighbours do not support it: the 84–100 % group shows +0.5 % (t 0.70, 207 days), and by year this group gives t 1.81 in 2020 and 0.87 in 2021. Among roughly 15 tables read, it does not stand out from chance.
- **F5:** Other angles show nothing beyond |t| 2.1 with consistent neighbours. These were: the 5-day excess return by the coin's 3-day move against the others' median (quintiles, |t| ≤ 1.22), by the others' median 3-day move (|t| ≤ 1.45), by weekday (|t| ≤ 1.19), by regime (|t| ≤ 1.39) and by volatility tercile (|t| ≤ 1.64). The book's mean daily return by coin ranges from -7.3 to +5.4 bps.

## Ideas
- No ideas: Across breadth, side, regime, size of the move, weekday, volatility and year, no pattern stands out from chance given the many angles read; the only cell with t above 2 (F4) is not graded and not stable across years, and the tested effect itself is about 0.4 % of a usual move (F1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
