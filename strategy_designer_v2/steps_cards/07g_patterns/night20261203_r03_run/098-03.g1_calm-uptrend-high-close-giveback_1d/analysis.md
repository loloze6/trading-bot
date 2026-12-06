---
line: 7.g patterns
backtest: 098-03.g1_calm-uptrend-high-close-giveback_1d
idea tested: 098-03.g1_calm-uptrend-high-close-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4070 USD
---
## Findings
- **F1:** The close-location gradient depends on which grid is used, so it is not a stable effect. On the 2-day grid from offset 0 the slope t of the excess return on close location is -2.86 (458 cases), but from offset 1 it is +1.07 (457 cases). On the 3-day grid the three offsets give -2.25, +2.11 and -3.31. The top close-location fifth's mean excess return also flips sign, -1.09 % (t -1.83) at offset 0 against +0.70 % (t 0.84) at offset 1.
- **F2:** The give-back after closes near the high is not seen at any horizon. At 1 day the top close-location fifth's mean excess return is +0.03 % (t 0.07, 924 cases). Over 5 days the top fifth gives -0.38 % (t -0.32, 181 cases). This matches step 5's unusual move of +0.02 % (t 0.08, 646 days) per 2-day case.
- **F3:** Splitting high closes further finds no give-back that stands out. High-close cases split by range tercile give means of -0.94 %, -0.39 % and -0.85 % (t -1.25, -0.63, -1.06). Split by volume tercile they give -0.85 %, -0.93 % and -0.25 % (t no lower than -1.54). By year the means run from -0.24 % to -1.17 % (t no lower than -1.20).
- **F4:** The few patterns that reach |t| > 2 all point upward, which is the long side, outside this research's short-only box. Over 2 days, the widest-range fifth gives +2.00 % (t 2.21). The highest relative-volume fifth gives +1.88 % (t 2.37). Low closes on high volume give +3.27 % (t 2.42). The longest-upper-wick fifth gives +1.71 % (t 2.08). These are 4 of roughly 60 cuts examined, so they are within what chance would produce.
- **F5:** Other single-variable cuts show no short-side pattern either. Fifths of the 1-day scaled return, 5-day scaled return, 20-day scaled return, distance to the 20-day high, volatility regime and candle body all have every |t| under 1.85 over 2 days. Every 5-day fifth has t of -1.50 or higher.
- **F6:** The book loses in every close-location fifth. Its mean bar gain is -9, -42, -18, -14 and -31 bps across the fifths, while its average short grows from -0.27 to -1.01. This fits a book paying the coin's upward drift: the total move is -0.26 % per case against a 0.30 % cost per trade, with no unusual move to offset it.

## Ideas
- No ideas: In rising calm markets, no short-side pattern stood out across about 60 cuts (close location, range, volume, wicks, scaled returns, distance to the high, volatility level, weekday, year, coin, three grid offsets and three horizons). The close-near-high give-back flips sign with the grid offset, and the only significant cuts are long-side rebounds that are within chance and outside the box.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
