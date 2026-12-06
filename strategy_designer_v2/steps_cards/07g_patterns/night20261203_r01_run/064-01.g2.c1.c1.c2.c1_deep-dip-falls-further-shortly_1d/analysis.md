---
line: 7.g patterns
backtest: 064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly_1d
idea tested: 064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3552 USD
---
## Findings
- **F1:** On the explore half, over 462 non-overlapping 3-day cases in rising agitated markets (270 days), the coins' mean 3-day return beat their normal drift by only +0.13 % (t 0.18), so there is no short-side drift to harvest in this regime.
- **F2:** The tested situation shows no short effect: the quintile of deepest 10-day falls was followed by a 3-day move of −0.65 % against drift (t −0.39, about 84 cases), against +2.90 % (t 2.09) after the strongest 10-day rises; the rank correlation with the 10-day return is +0.088 (p 0.07), the opposite of the idea's sign.
- **F3:** The strongest patterns in this regime run long, not short: closes in the top quintile of nearness to the 30-day high were followed by +2.70 % against drift (t 2.30), and the widest daily ranges against their 30-day mean by +2.86 % (t 1.65, rank correlation 0.129, p 0.015); nearness to the high in a rising market is already held long by 034-01 and 034-01.b1.
- **F4:** No short-side cell stood out across the roughly 80 cells I looked at: the lowest quintiles of 1-, 3-, 10- and 30-day return, 30-day high and low distance, close position in the day's range, range width, 30-day and 5-day volume change, short against long volatility, and distance to the 50-day mean have t between −0.76 and +3.48. The worst weekday, Thursday, has −1.62 % (t −1.82, 66 cases). The worst year, 2018, has −5.57 % (t −2.15, only 14 cases). None of these survives the number of angles looked at.
- **F5:** The brief's own variable gives no short either: 30-day volume growth against the prior month has a rank correlation of −0.072 (p 0.31, 205 cases), and its top quintile moved −0.15 % (t −0.06). Its per-coin correlations change sign, from +0.081 on BTC to −0.282 on XRP.

## Ideas
- No ideas: In rising agitated markets, every short-side angle I examined stayed inside chance once the many angles are counted (F1, F2, F4, F5). These were past returns at 1 to 30 days, distance to the 30-day high and low, range width and close position, volume change, volatility ratio, the 50-day mean, weekday, coin and year. The only patterns near significance point long and repeat ideas already held (F3).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
