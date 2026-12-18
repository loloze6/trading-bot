---
line: 7.g patterns
backtest: 133-06.b2.b2_agitated-underrun-next-day-bounce_1d
idea tested: 133-06.b2.b2_agitated-underrun-next-day-bounce
step 5: none
step 6: none
mode: one call
explorations: 2
cost: 0.2897 USD
---
## Findings
- **F1:** The record given to this step is empty: `data["bars"]` holds 0 coins and 0 rows, both across round 1 (`list(bars.keys())[0]` raised IndexError) and across round 2 (no coin, no window, no non-empty frame), so no forecast, position, trade, regime or bar return could be measured.
- **F2:** The rest of the record agrees with an empty backtest: step 5's verdict and step 6's check are both "none", the idea's size was not measured, and no cost of a trade is recorded.

## Ideas
- No ideas: The backtest's bars table held 0 coins and 0 rows, so nothing could be examined (forecast, positions, trades, regimes, bars by volatility, weekday or around the book's largest days) and no pattern can be told from chance; this record should be rebuilt by step 4 before it is read again.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
