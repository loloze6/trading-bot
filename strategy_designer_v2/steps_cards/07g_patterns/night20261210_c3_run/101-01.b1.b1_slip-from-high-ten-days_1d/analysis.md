---
line: 7.g patterns
backtest: 101-01.b1.b1_slip-from-high-ten-days_1d
idea tested: 101-01.b1.b1_slip-from-high-ten-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4419 USD
---
## Findings
- **F1:** In rising calm grid cases of the explore half, the raw slip below the 20-day high close, counted in 30-day usual moves and never standardised, does predict the 10-day return net of the coin's drift in the idea's direction: correlation +0.24, t 2.63 on 115 independent cases. Deeper slips are followed by lower returns, yet the tested forecast, which re-scales the slip by its own 60-bar history (`standardise`), gave a slope t of only −0.86 in its idea's direction.
- **F2:** The effect does not depend on where the grid starts. On all ten 10-bar grid offsets, the correlation of the 10-day drift-removed return with the slip (0.09 to 0.34) and with the 20-day range position (0.13 to 0.34) is positive, on 99 to 117 cases each.
- **F3:** Sorted by where the close sits in its 20-day low-to-high range, the lowest quarter of rising calm cases (mean slip −3.9 usual moves, 29 cases) returned −1.87 % raw and −5.10 % against the coin's drift over 10 days. The highest quarter returned +11.4 % raw and +8.2 % against drift. The lowest quarter's raw move is about 6 times the 0.29 % cost of a trade.
- **F4:** The relation grows with a longer lookback and a longer horizon. The correlation of the drift-removed return with the range position is 0.26 (t 2.62, 97 cases) for a 40-day range over 10 days, and 0.43 (t 3.18, 46 cases) for a 40-day range over 20 days. For a 10-day range over 5 days it is 0.17 (t 2.73, 257 cases).
- **F5:** The range position and the slip carry the same information. Fitted together, neither holds on its own (t 0.45 and t 0.71), so the effect is "how far down from the recent top the close sits", not a separate range effect.
- **F6:** The 20-day return in usual moves sorts the same rising calm cases just as well: correlation +0.28, t 3.04, 115 cases. Its lowest quartile returned −2.5 % against drift and its highest +7.5 %.
- **F7:** The low-half cases (close in the lower half of its 20-day range) fell against drift on 6 of the 7 coins that have them: ADA −8.4 %, BCH −6.8 %, ETH −2.5 %, XMR −1.5 %, XRP −1.7 %, TRX −0.5 %, with BTC the exception at +0.9 %. By year they fell in 2018, 2019 and 2021, but not in 2016 to 2017, with 2020 flat (+0.3 %).
- **F8:** The book lost in every slip tercile even so: −0.27 %, −0.17 % and −0.70 % a day, with a mean allocation of −0.92, −0.80 and −0.69. Rising calm coins drifted +3.9 % per 10 days on the grid, so a short held on almost every regime day (95 %) pays that drift on shallow slips.

## Ideas
- `101-01.b1.b1.g1_calm-uptrend-low-range-position` (from F3, F4, F5, F2, F7): In a rising, calm market, the lower a coin's close sits within the range between its lowest and highest close of the past 40 days, the larger its fall over the next 20 days.
- `101-01.b1.b1.g2_absolute-usual-move-slip` (from F1, F2, F8): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, counted in its 30-day usual daily moves and read as that absolute count rather than against the slip's own recent level, the larger its fall over the next 10 days.
- `101-01.b1.b1.g3_calm-uptrend-weak-month-fades` (from F6, F3, F7): In a rising, calm market, the weaker a coin's 20-day return counted in its 30-day usual daily moves, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
