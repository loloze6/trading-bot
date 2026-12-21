---
line: 7.e profitable but not proven
backtest: 136-01.g1.b1_choppy-agitated-fall-rebound_1d
idea tested: 136-01.g1.b1_choppy-agitated-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6120 USD
---
## Findings
- **F1:** The book's gain comes mostly from the days after a large fall. In choppy agitated, the 63 coin-days whose fall that day was at least one 20-day swing carried 1.20 of the 1.95 summed daily book returns, a mean of 191 bps a day at a mean position of 0.69. The 211 days with smaller falls averaged 22 bps at a position of 0.46, and the 350 days with no fall averaged 8 bps at a position of 0.15.
- **F2:** The tested forecast is positive on every down day, so most of the plan's cases are small falls, and small falls carry no rebound. In choppy agitated, falls under one 20-day swing are followed by an unusual 2-day move of +0.04 % (t 0.05, 108 cases on 91 days). Falls of at least one swing are followed by +6.14 % (clustered t 2.68, 28 cases on 23 days). This is why the plan's weighted mean only reached t 1.44 and its Spearman was only 0.08.
- **F3:** The rebound grows faster than the fall, so it is convex in the scaled fall. On the 1-day grid in choppy agitated, falls in the bands (0, 0.5] and (0.5, 1] swing are followed by +0.49 % and +0.09 %. Falls in (1, 1.5], (1.5, 2] and above 2 swings are followed by +3.16 %, +3.20 % and +3.06 % (t 2.02, 2.14 and 1.30). On the 2-day grid, the (1, 1.5] and (1.5, 2] bands give +5.70 % (t 2.38) and +8.65 % (t 3.07).
- **F4:** The rebound lives in the next one to two days and is gone after that. On non-overlapping grids in choppy agitated, falls are followed by an unusual move of +0.96 % at 1 day (t 2.30, 274 cases) and +1.30 % at 2 days (t 1.71, 136 cases). At 3 days it is +0.07 % (t 0.07, 84 cases) and at 5 days +0.52 % (t 0.28, 60 cases). The large-fall 1-day move is +3.14 % (clustered t 2.26, 63 cases on 49 days).
- **F5:** The large-fall rebound is not one period or one coin. Its 1-day unusual move is positive in 9 of the 10 windows that hold such a case, including w15 (+3.76 %, 15 cases) and w17 (+3.65 %, 21 cases). It is positive in 6 of 7 coins, the exception being ATOM (-2.23 %, 3 cases). ZEC gives +2.35 % over 23 cases and LTC +2.88 % over 15.
- **F6:** The market's own rise is a large part of what the book earns, and the book barely beats holding. On the regime's days, the book's mean is 29.7 bps a day (t 2.58, 466 days, Sharpe 2.28). Holding the same coins on those days gives a Sharpe of 2.10. The market-rise part of the book is 8.9 bps a day. The gain is also concentrated: the top 10 days give 75 % of the summed daily return, and the median day is 0.
- **F7:** The rebound is not tied to a close near the day's low, as the brief says. On the 2-day grid in choppy agitated, falls with a close in the lower third of the range are followed by +1.51 % (t 1.37, 60 cases), the middle third by +0.79 % (t 0.67, 65 cases), and the upper third by +3.13 % (t 1.64, 11 cases).
- **F8:** The effect is weaker in choppy calm, so the agitated regime is where it lives within the brief's choppy market. Falls of at least one swing in choppy calm are followed by +0.76 % at 1 day (clustered t 1.17, 85 cases) and +1.55 % at 2 days (t 1.46, 38 cases). The same falls in choppy agitated give +3.14 % and +6.14 %.
- **F9:** Falling agitated shows a similar fall rebound, at +0.93 % over 1 day (t 3.13, 215 cases). That regime is already held on the map: "scaled fall rebound more coins" and others. A convex scaled-fall rebound in choppy agitated, idea 136-01.g1.e2, is also already held, so the new element here is the one-day horizon.

## Ideas
- `136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day` (from F1, F2, F3, F4, F5, F7, F8): In a choppy, agitated market, the further a coin's one-day fall exceeds its 20-day swing of daily returns, the larger its rise over the next day. The rise grows faster than the fall, so falls of a fraction of a usual day add little and falls of more than a usual day add most, wherever the day closed in its range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
