---
line: 7.g patterns
backtest: 058-02.b1.b2.b1.b1_choppy-calm-range-position_1d
idea tested: 058-02.b1.b2.b1.b1_choppy-calm-range-position
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3953 USD
---
## Findings
- **F1:** In the choppy calm days of this explore half there are only 108 grid cases of 5 days (5 coins, 73 days), with a mean excess 5-day return of -1.00 % (t -0.85); the range position does not order the following return (Spearman rho 0.081, p 0.46, 88 cases), matching step 5's no effect (slope t 0.27, 537 cases).
- **F2:** The idea is smaller than the cost of a trade: its unusual move is +0.20 % per 5-day case (t 0.36, 393 days, strength 0.012), and its total move is +0.25 %, which is 0.7 times the 0.35 % cost of one trade.
- **F3:** The brief's reversion does not show at either edge in choppy calm markets: closes in the top quarter of the 20-day range are followed by +1.98 % excess over 5 days (t 0.86, 21 cases), not a fall; closes in the bottom quarter are followed by -0.30 % (t -0.11, 13 cases), not a rise.
- **F4:** Closes in the middle half of the range do worse than the edges: -2.36 % over 5 days (t -1.97, 54 cases, 40 days) and -5.59 % over 10 days (t -2.50, 26 cases, 19 days). This rests on very few independent days.
- **F5:** Across the twelve other angles read in choppy calm markets (the 1-, 5- and 20-day return, the bar's close location, volume, the volatility ratio, the days spent in the regime, weekday, coin and window), every sorting has |rho| ≤ 0.135 (all p ≥ 0.16). The isolated extremes do not grade and are what that many cuts produce by chance: one middle quintile of the 1-day return at -8.32 % with t -3.27, and Friday at +3.99 % with t 2.71.
- **F6:** The book's long days earned 15.5 bps a day (t 0.68, 274 coin-days) and its short days lost 7.9 bps (t -0.42, 279 coin-days). The 20 largest coin-days carry 66.6 % of gain against a 20.6 % total, so the book's +13 % a year rests on a few days, not on the signal.
- **F7:** Choppy calm days are 13 % of the coins' days, and no window has more than 47 grid cases (w18, -3.39 %, t -1.92). The data cannot grade any situation inside this regime at the 5- to 10-day horizon.

## Ideas
- No ideas: Across the range position, recent returns, close location, volume, volatility ratio, regime age, weekday, coin, window, horizons of 2, 5 and 10 days, the book's sides and its extreme days, nothing in choppy calm markets for longs stands out from chance on these few independent days (best |t| 2.5 on 19 days, not graded). The tested idea's move per case (+0.25 % total) is below the 0.35 % cost of a trade, so no change of holding or sizing would make it pay.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
