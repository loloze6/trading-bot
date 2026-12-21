---
line: 7.g patterns
backtest: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated_1d
idea tested: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4015 USD
---
## Findings
- **F1:** The tested grading runs the wrong way. Among agitated grid bars with a positive forecast, the smallest-forecast third ends +8.9 % above drift over 5 days (t 2.83, 50 cases), while the upper two thirds end only +1.1 % (t 0.68, 100 cases). This matches step 5's negative slope (t -1.89, 423 cases) and an unusual move of -0.00 % per case.
- **F2:** The book's edge over holding is thin. Its Sharpe beats holding's by only 0.05, and per year it earns a fraction of the coins' own daily mean (for example 2020: +0.08 % a day against the coins' +0.44 %; 2021: +0.10 % against +0.43 %). Its gain is mostly the market's drift on agitated days, not timing.
- **F3:** The one stronger cut does not hold up. On agitated 5-day grid bars, the lowest third of absolute 20-day volatility ends +3.2 % above drift (t 3.08, 157 cases), and the other two thirds end at -0.6 % and -0.8 % (t -0.61, -0.61). But measured as the coin's own 20-day versus 60-day volatility, its low quintiles give -0.4 % and +0.6 % (t -0.24, 0.33), and the day-clustered t of that low-ratio group is 0.05 (71 days). The absolute cut looks like a mix of coins and years, not a property of each coin.
- **F4:** Calm regimes show a mild underperformance that cannot be told from chance:
- **F5:** The other angles show no stable gradient. By 20-day return within each trend, the quintiles swing non-monotonically:

## Ideas
- No ideas: Across about 60 groups (regimes, the forecast, 1-day, 5-day and 20-day returns, volatility level and ratio, weekday, year, coin), nothing stands out beyond what that many looks produce. The only t above 3 (low absolute volatility in agitated markets, F3) disappears when measured against each coin's own volatility, and the reversed grading of the forecast (F1) rests on 50 cases.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
