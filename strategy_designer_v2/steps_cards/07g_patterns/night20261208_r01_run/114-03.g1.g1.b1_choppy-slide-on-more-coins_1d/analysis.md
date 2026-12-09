---
line: 7.g patterns
backtest: 114-03.g1.g1.b1_choppy-slide-on-more-coins_1d
idea tested: 114-03.g1.g1.b1_choppy-slide-on-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4580 USD
---
## Findings
- **F1:** In a choppy market that the coin entered from a rising state, its next 10 days fall short of its normal drift by 4.6 % (t -2.29, 109 cases on 53 days); after a falling state the shortfall is only 1.9 % (t -1.02, 81 cases). This is consistent across coins: 9 of 10 are negative (DOGE -12.4 % t -3.16, TRX -9.9 % t -3.16, LTC -5.2 % t -2.43, BCH -7.1 % t -2.28). It is also consistent across years: 5 of 6 are negative (2021 -5.9 % t -2.68, 2019 -11.5 % t -4.02). The book's own 10-day return on these cases was -0.28 %.
- **F2:** The total move in F1 is small. The mean 10-day return there is -0.19 %, below the 0.30 % cost of a trade, so a short only pays where the coin actually falls. In the agitated part (50 cases, 29 days) the shortfall is 4.6 % (t -2.24) and the total move is -1.0 %, about 3 times the cost.
- **F3:** Inside the choppy state, the younger the state, the weaker the coin. Excess 10-day return is -3.3 % at 0-20 days of age (t -2.07, 165 cases), -3.3 % at 21-40 days (t -1.51, 38 cases), and +2.1 % at 41-80 days (12 cases). The slope of excess return on the state's age is +0.0019 per day (t 1.61, 217 cases).
- **F4:** The tested grading is not in the bars. In choppy, the deepest 20-day falls (lowest quintile) are followed by -3.8 % excess (t -0.98), less than the next quintile's -6.9 % (t -2.93). The positive slope of excess return on the 20-day return (+0.097, t 2.33) comes from the rise side (top quintile +1.8 %). Its calm form (slope t 2.34) is already held by 067-02.b1.b1.d3, "calm choppy month rise continues".
- **F5:** The brief's own effect, a young falling state falling more than an old one, does not show. Falling states 0-20 days old give -2.0 % excess (t -0.71), 21-40 days +2.2 % (t 0.78), and 41-80 days -4.5 % (t -1.47). In falling calm, the slope on age is +0.00003 (t 0.05).
- **F6:** The coin underperforms holding in falling calm by 4.5 % over 10 days (t -2.28, 152 cases). That cell already holds 8 proven short strategies, so this is not a discovery.
- **F7:** I looked at about 60 groupings in total, and the strongest t-values are 2.2 to 2.9 (one year at 4.0 on 6 cases). F1 only stands out through its consistency across coins and years, so the idea below is a weak candidate, not a strong one.

## Ideas
- `114-03.g1.g1.b1.g1_fresh-turn-from-rise-fades` (from F1, F2, F3, F7): In a choppy market that the coin entered from a rising market, the fewer days since it left the rise, the lower its return over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
