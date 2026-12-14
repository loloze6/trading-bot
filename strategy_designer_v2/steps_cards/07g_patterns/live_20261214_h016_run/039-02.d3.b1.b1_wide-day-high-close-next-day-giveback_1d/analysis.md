---
line: 7.g patterns
backtest: 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback_1d
idea tested: 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4296 USD
---
## Findings
- **F1:** In choppy agitated markets, the day's return points the next day the other way: the top quintile of the one-day return was followed by a next-day excess of -0.93 % and the bottom quintile by +1.84 %, a spread of -2.77 % (Welch t -3.31, 597 cases). The short half alone is weaker: t by day -1.51, against +2.33 for the long half.
- **F2:** In the same regime, the close's place in the day's range measured as a share of the range (clv) separates the next day more clearly than the tested percent-of-price distance. The top quintile was followed by -1.02 % (t by day -1.81) and the bottom by +1.15 %, a spread of -2.18 % (t -3.20, 600 cases). The percent-of-price measure gave a spread of -2.60 % at t -2.60.
- **F3:** This next-day reversal is strongest in choppy agitated markets. The clv spread was -2.18 % (t -3.20) there, against -1.15 % (t -1.87) in choppy calm, -0.08 % (t -0.13) in falling agitated, -0.28 % (t -0.67) in rising agitated and +0.27 % (t 0.54) in rising calm. The one-day-return spread was -2.77 % (t -3.31) there, against -0.89 % (t -1.34) in choppy calm and +1.34 % (t 2.20) in rising calm.
- **F4:** The day's body (close minus open, as a share of price) points the same way in choppy agitated markets. Its top quintile was followed by -0.67 % and its bottom by +1.82 % (spread t -2.94, 600 cases).
- **F5:** The reversal fades with the horizon. Over 3 days the clv spread fell to t -0.67 and the one-day-return spread to t -0.91 (about 200 non-overlapping cases), so the effect is a next-day effect.
- **F6:** The tested book's short positions in choppy agitated markets earned on average +0.040 % per position-day before costs (301 position-days). Per year the mean ranged from +0.70 % in 2017 to -0.42 % in 2019 and was about 0 in 2020 and 2021. That is far under the 0.31 % a trade costs.
- **F7:** Not counted as a pattern: next-day excess by weekday in choppy agitated markets gave Tuesday +2.39 % (t 3.15) and Thursday -1.23 % (t -2.28). That is one of seven groups among about 110 comparisons in all, with no theory behind it, so I treat it as chance.

## Ideas
- `039-02.d3.b1.b1.g1_agitated-chop-up-day-giveback` (from F1, F3, F5): In a choppy, agitated market, the larger a coin's rise over the day just closed, the larger its fall over the next day.
- `039-02.d3.b1.b1.g2_range-share-high-close-giveback` (from F2, F3, F4, F5): In a choppy, agitated market, the closer a coin closes to the top of its day's high-low range, measured as a share of that range, the larger its fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
