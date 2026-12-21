---
line: 7.g patterns
backtest: 133-01.c1.c1_calm-broad-rises-revert_1d
idea tested: 133-01.c1.c1_calm-broad-rises-revert
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4370 USD
---
## Findings
- **F1:** The tested contrast is not in the bars. On the 5-day grid, a coin's signed 5-day unusual move did not differ by how many other coins moved with it: +1.09 % (t 1.09, 154 cases, 55 days) for the cases least in agreement with the market and +0.69 % (t 0.65, 281 cases, 85 days) for the most in agreement, with a Spearman correlation of -0.05 between agreement and signed continuation. The breadth itself (net share up) related to the next 5 days with a Spearman correlation of only 0.03.
- **F2:** Broad rises did not give back. Coins up over 3 days while the other coins rose broadly were followed by an unusual 5-day move of +0.60 % (t 0.33, 139 cases, 40 days), and rises in calm were followed by -1.41 % (t -0.88, 97 cases, 39 days). Together with step 5's -0.27 % (t -0.51) in the short direction, the reversal the brief claims does not show.
- **F3:** The book's result is its short exposure to the coins, not timing. Its daily return correlates -0.33 with the coins' mean daily return. On its worst 5 % of days the coins rose +499 bps on average, and on its best 5 % they fell -524 bps. Its mean was -0.24 bps a day against the coins' +32 bps.
- **F4:** The one grading that reached t 2 is already on the map. In a rising trend, the strongest volatility-scaled 3-day rises (top fifth) were followed by an unusual 5-day move of +5.37 % (t 2.10, 67 cases, 49 days), against +2.75 % (t 1.38) for the next fifth. This is rising-market continuation, which the map already holds 31 times in rising calm and 14 times in rising agitated.
- **F5:** The other signals near t 2 do not hold up across the samples I looked at. Coins up over 3 days in a choppy trend gave -3.49 % over 5 days (t -2.41, 80 cases, 47 days), but on the wider grid the choppy top quintiles show -0.53 % and -0.59 % (t -0.36, -0.38). A moderate down day (-2 to -1 of its 20-day swing) in an agitated market was followed by +1.73 % the next day (t 2.74, 133 cases), but the map already holds agitated rebounds 15 times. Weekdays show no effect (every |t| < 1.6).

## Ideas
- No ideas: I compared about a hundred cells across breadth, agreement, trend, agitation, move size, volatility ratio, weekday and the book's extreme days. The brief's breadth contrast is absent (F1, F2), the only cells near t 2 are either already held on the regime map (F4, F5) or do not hold up from one sample to the next (F5), and none stands out enough to count as more than chance given how many angles were looked at.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
