---
line: 7.b inconclusive
backtest: 037-02.d2_falling-agitated-sweep-rebound_1d
idea tested: 037-02.d2_falling-agitated-sweep-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4007 USD
---
## Findings
- **F1:** The test's result is on the predicted side but too thin to clear the bar. On the explore half, in-regime down days are followed by a next-day excess return of +0.76 % (t 1.44, 195 cases on 89 days). By forecast quartile the excess rises from +0.14 % and +0.17 % at the bottom to +0.83 % and then +1.89 % at the top, where t is 2.55. Step 5's own measure is +0.34 % (t 1.30, 576 days), and its size check is +0.17 % unusual move with t 0.70.
- **F2:** The size of the fall carries most of the grading.
- **F3:** The tested measure of width, the range in excess of the closing loss, does not grade the rebound. Its Spearman correlation is -0.045, and its quartiles run +1.40 %, +0.04 %, +0.36 %, +1.22 % with no order. This part of the product dilutes the forecast.
- **F4:** The brief's own measure of width shows the effect more clearly: the day's range against the coin's mean range over the previous 20 days.
- **F5:** The effect is positive in every part of the data, but each part is small.
- **F6:** Large falls (over 3.27 %) rebound more inside the regime than outside it: +1.33 % (t 1.65, 73 cases on 41 days) against +0.75 % (t 1.93, 940 cases). The regime holds the stronger effect, but has few cases to show it.
- **F7:** Per case the total move is +0.27 %, 0.8 times the 0.33 % a trade costs, and the unusual move is 0.5 times the cost. A version whose cases are the largest falls on the widest days (the +1.9 % to +2.9 % groups of F1 and F4) is what could cover the cost.

## Ideas
- `037-02.d2.b1_sweep-rebound-more-coins` (from F1, F5, F6): In a falling, agitated market, the larger a coin's one-day fall and the further that day's high-to-low range stretches beyond the size of the closing loss itself, taken together, the larger the rise over the next day.
- `037-02.d2.b2_wide-day-fall-rebound` (from F2, F3, F4, F7): In a falling, agitated market, the larger a coin's one-day fall and the wider that day's high-to-low range against its own ranges of the past 20 days, taken together, the larger the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
