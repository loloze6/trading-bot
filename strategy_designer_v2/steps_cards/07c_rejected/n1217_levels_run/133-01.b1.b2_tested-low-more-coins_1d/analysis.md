---
line: 7.c no effect
backtest: 133-01.b1.b2_tested-low-more-coins_1d
idea tested: 133-01.b1.b2_tested-low-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4621 USD
---
## Findings
- **F1:** In a falling market, a 5-day fall that brings the close to within 2 % above at least one 90-day swing low (2-bar pivots) is followed by a fall: the mean long-side unusual move is -2.01 % over 3 days (t -2.95, 154 cases on 109 days) and -2.94 % over 5 days (t -2.35, 95 cases on 68 days). The total moves are -1.06 % and -1.44 %, about 3 to 4 times the 0.33 % cost of a trade.
- **F2:** The same 5-day falls in a falling market with no tested low near the close show no move: -0.16 % over 3 days (t -0.22, 324 cases) and -0.42 % over 5 days (t -0.30, 195 cases). The fall belongs to the retest of a low, not to the fall alone.
- **F3:** The fall grows with the number of tests. Over 3 days it is -1.66 % with one tested low near the close (t -2.04, 103 cases) and -2.72 % with two or more (t -2.74, 51 cases). Over 5 days it is -2.60 % (71 cases) against -3.94 % (24 cases). The Spearman correlation between the count and the 5-day unusual move is -0.12 over 290 cases.
- **F4:** The plan's situation of 3 or more tested lows near the close is rare in falling markets: only 7 five-day grid cases with 3 or more and 4 with exactly 3. The strategy also shorted 9 of its 45 five-day cases with no tested low within 2 % below the close. So the test measured a thin, partly different situation instead of the retest from the first bounce on, where the effect shows.
- **F5:** The strategy's own short bars in the explore half point the idea's way: -1.89 % over 3 days (t -2.46, 70 cases) and -2.84 % over 5 days (t -1.67, 45 cases). Step 5's +0.30 % (t 0.56, 481 cases over all windows, with its own case rule) does not show up in these bars, so the 5-day horizon and the case selection blurred an effect that is clearest at 3 days.
- **F6:** The retest fall has the same sign in every period and on most coins (5 days, one or more tested lows). By window group: w1-w9 -3.33 % (t -1.63), w10-w14 -1.31 % (t -0.87), w15-w18 -6.78 % (t -1.76). By coin: ETH -3.50 % (t -2.04, 16 cases), XRP -3.42 % (t -2.41, 23 cases), LTC -1.20 % (t -0.64), XMR -0.79 % (t -0.33).
- **F7:** By agitation, the fall is clearer in calm falling markets: -3.01 % over 5 days (t -1.94, 56 cases) in calm, against -1.74 % (t -0.50, 16 cases) in agitated.
- **F8:** The brief's break leg has no reliable effect in a falling market. After a close breaks below a tested low, the 5-day unusual move is -1.74 %, -2.91 % and -1.69 % for levels touched 1, 2 and 3 or more times (|t| at most 1.21). Over 10 days, the 3-or-more case turns to +8.42 % (t 1.13, 11 cases).

## Ideas
- `133-01.b1.b2.c1_retested-low-falls-three-days` (from F1, F2, F3, F4, F5, F6): When a coin's price comes back down, after falling over the past 5 days, to a low it has bounced from over the past 90 days, it falls over the next 3 days, and the more often that low has been tested before (counting from its first bounce), the larger the fall, only while the coin is in a falling market.
- `133-01.b1.b2.c2_calm-bear-retest-falls` (from F1, F3, F7): In a falling, calm market, when a coin's price comes back down, after falling over the past 5 days, to a low it has bounced from over the past 90 days, it falls over the next 5 days, and the more often that low has been tested before, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
