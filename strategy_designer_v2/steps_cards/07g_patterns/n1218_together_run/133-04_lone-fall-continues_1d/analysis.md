---
line: 7.g patterns
backtest: 133-04_lone-fall-continues_1d
idea tested: 133-04_lone-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5824 USD
---
## Findings
- **F1:** The tested lone fall shows no continuation; after it, the coin's drift-adjusted 5-day return continues the fall by -0.84 % (t -0.56, 167 grid cases, 106 days), against +1.38 % (t 1.00, 466 cases, 133 days) after a fall shared by most coins, so the sign is the opposite of the brief's contrast but cannot be told from chance.
- **F2:** The rise side looks the same; a lone 3-day rise continues by -0.24 % (t -0.17, 171 cases) and a broad one by +1.15 % (t 0.77, 475 cases), and no split by move size gives a cell above t 2.3 among the 12 cells read.
- **F3:** The best whole-sample gradient is the breadth of the other coins: the coin's drift-adjusted 5-day return rises by 4.07 % per unit of (0.5 − share of others that fell), with t 1.95 over 996 cases and 266 days; the market's own 3-day z-score gives slope t 0.95 and the coin's own 3-day z-score gives slope t 1.50, all below what many angles require.
- **F4:** By regime, the strongest cell is falling calm, where a 3-day fall continues by 3.17 % (t 2.05, 99 cases, 54 days); this is one of 18 regime×direction cells, so it is not distinguishable from chance.
- **F5:** The book's 800 short trades lost 3.70 % each after fees (median -2.43 %); on its 2,523 non-zero coin-days it lost 8.7 bps a day while the coins it held gained 16.7 bps on those same days, so the loss is the short side paying the coins' rise.
- **F6:** The size per case does not cover the cost; the unusual move is +0.00 % (t 0.00), and the total move of -0.71 % is about 2.1 times the 0.33 % cost of a trade against the bet.
- **F7:** Other angles show nothing stable. Wednesday's -2.71 % (t -2.10) is one of 7 weekdays. The forward return grouped by the share of others that fell (five bins) and the relative move against the other coins (five quintiles) have no |t| above 1.7. The book's daily mean is negative in 11 of the 15 windows that traded.

## Ideas
- No ideas: I read 12 coin×breadth×size cells, 18 regime×direction cells, the breadth, market and own-move gradients, volatility terciles, weekdays and the book by window and coin. No pattern stands out from chance: the best is a breadth gradient at t 1.95 and a falling-calm cell at t 2.05, both expected among this many reads on 996 cases. The brief's contrast between broad moves reverting and lone moves continuing is not in these bars, and the sign that does show runs against it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
