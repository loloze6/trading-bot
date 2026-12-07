---
line: 7.g patterns
backtest: 064-01.b1_volume-shrink-rises-more-coins_1d
idea tested: 064-01.b1_volume-shrink-rises-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3744 USD
---
## Findings
- **F1:** In the explore half's rising agitated grid cases (358 non-overlapping 5-day cases), the 30-day volume log ratio does not grade the next 5 days' move against the coin's drift. The Spearman rho is +0.053 (p 0.32), and its sign runs against the idea. The most-shrunk quintile (mean log ratio -0.72) gives +0.31 % (t 0.21), while the most-grown quintile (+0.70) gives +0.93 % (t 0.47). The middle quintiles are -0.57 % and -1.11 %. This agrees with step 5's t of -0.78 on 817 cases.
- **F2:** The tested idea's move per case is smaller than a trade. Its total move is +0.28 % against a cost of 0.33 %, and its unusual move is +0.16 % (t 0.20 over 331 days). The book lost: Sharpe -0.95, yearly return -31.9 % over 4.78 years, with a position on 99 % of its regime days.
- **F3:** The strongest graded pattern among nine bar features was distance from the 20-day high. The quintile closest to the high (mean -0.1 % below it) was followed by +3.47 % over 5 days against drift (t 1.96, 60 cases). The overall rho is only 0.093 (p 0.11), and nearness to a high in rising markets is already held on the regime map (034-01, 034-01.b1, 034-01.e1).
- **F4:** No other angle passed chance once the number of comparisons is counted. The 5-day return gave rho 0.090 (p 0.097). The 20-day return gave 0.036 (p 0.54), 20-day volatility -0.019 (p 0.75), the short-to-long volatility ratio 0.075 (p 0.20), close location 0.007 (p 0.90), volume spike -0.054 (p 0.36) and the 1-day return 0.007 (p 0.90).
- **F5:** The isolated quintile t-values above 2 do not form a grade. They are 2.18 in the middle 20-day-volatility quintile, 2.52 in the fourth volatility-ratio quintile and -2.26 in the middle 1-day-return quintile, each next to quintiles of the opposite sign. With 45 quintile cells read, about two such values are expected from chance alone.
- **F6:** Weekday means range from -1.59 % to +1.36 % on about 50 cases each, which is within noise for a 5-day standard deviation of about 13 %. Year means swing from -9.25 % in 2018 (11 cases) to +3.23 % in 2017 (102 cases), so the regime's excess return is carried by individual years, not by a stable pattern.

## Ideas
- No ideas: In rising agitated markets, volume shrinkage, the past 5-, 20- and 60-day path, volatility level and change, close location, volume spikes, weekday and year all showed no graded pattern beyond chance across nine features. The one near-significant gradient, nearness to the 20-day high (rho 0.093, p 0.11), is already held on the regime map. The brief's effect, more rise after shrunk volume, reads with the opposite sign and is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
