---
line: 7.g patterns
backtest: 104-02.d1.b1_stretch-near-low-more-coins_1d
idea tested: 104-02.d1.b1_stretch-near-low-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3960 USD
---
## Findings
- **F1:** In rising agitated bars, the 3-day range in 20-day return standard deviations does not grade the next 5 days. Across all 358 non-overlapping 5-day cases the slope t is 0.12. The quintile means of the excess return run +1.7 %, -0.3 %, +1.8 %, -3.5 %, +3.1 %, with no order. So the brief's claimed effect is not in these bars.
- **F2:** Where the close sits in its last 10 days' high-low range grades the next 5 days' excess return in rising agitated bars, the higher the better. The slope is +0.068 with t 2.53 over 329 cases. Leaving out one window gives a t between 1.85 and 2.88. The slope is positive on 5 of the 6 coins (ATOM is negative). Over 3 days the t is 2.15 (559 cases); over 10 days it is 0.89 (161 cases). This is the near-the-high continuation that the regime map already holds in rising markets (034-01.b1, "nearness to high 10 days"; 034-01, "rising nearness to high rises").
- **F3:** The tested idea's location runs the wrong way. Cases closing in the lower half of their 3-day range average -1.6 %, -2.7 % and -0.04 % by stretch tercile (38, 38 and 48 cases). Cases in the upper half average +2.9 %, +1.9 % and +0.8 % (61, 61 and 51 cases). Within the upper half, a wider stretch gives less, not more. Step 5's size agrees: the unusual move is -1.14 % per case (t -1.56, 418 days).
- **F4:** The book's trades look good one by one but do not follow the forecast. There are 653 trades, with a mean net trade return of +2.52 % and 66.8 % winners, yet the entry forecast and the trade result correlate at only 0.02. The book's Sharpe of 0.13 trails holding by 0.29, so its gains come from the regime's drift, not from the stretch grading.
- **F5:** No other angle stood out once the number of looks is counted. The 3-day return, the 1-day return, the 20-day return, the single-day range, the 5-to-20-day volatility ratio, the 20-day volume ratio, the weekday and the coin all have a slope |t| of 1.4 or less. The only lone buckets near |t| 2.5 are isolated quintiles out of about 45 tested (the volatility ratio's 4th, +4.9 % with t 2.52; the stretch's 4th, -3.5 % with t -2.45).

## Ideas
- No ideas: The brief's multi-day range stretch grades nothing in rising agitated bars (F1, F3), and the one pattern that stands out, a close near the top of its 10-day range continuing (F2), repeats nearness-to-high strategies the regime map already holds in rising markets, while every other angle looked at (F5) is indistinguishable from chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
