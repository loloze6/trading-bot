---
line: 7.b inconclusive
backtest: 133-03.g1.b1.d3_deep-agitated-choppy-rebound_1d
idea tested: 133-03.g1.b1.d3_deep-agitated-choppy-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4051 USD
---
## Findings
- **F1:** The tested measure is on the predicted side but below the bar: +0.162 % per case, t 1.21, over 936 cases on 625 days. My own unweighted reading of the choppy agitated down days agrees on the direction. They show a next-day excess return of +0.96 % (t 2.30, 274 grid cases in the explore half, 56.6 % up), which fades at longer horizons: t 1.68 at 2 days, 0.00 at 3 and 0.25 at 5.
- **F2:** The rebound is graded by the depth of the fall and sits mostly in the deepest falls. In choppy agitated, the top quartile (falls over 0.85 usual moves) gives +2.46 % next day (t 2.43, n 69), against +0.79 %, -0.33 % and +0.92 % for the three lower quartiles. The correlation of the squared scaled fall with the next-day excess is 0.23.
- **F3:** The book's measure is diluted by middle-sized falls that it already holds. The second quartile carries a mean position of 0.39 and a weighted excess of -0.66 % (t -1.38). The third and fourth quartiles hold 0.66 and 0.71 and earn +0.91 % (t 2.04) and +1.32 % (t 2.33).
- **F4:** The same graded rebound appears in every agitated market, not only the choppy one:
- **F5:** The cases are too few and too concentrated to clear the bar.
- **F6:** Per case, the unusual move of +0.20 % (t 0.67, 398 days) is 0.7 times the 0.28 % cost of a trade. The total move of +0.35 % is 1.3 times the cost, so only the deep-fall cases of F2 to F4 can make the book pay.

## Ideas
- `133-03.g1.b1.d3.b1_deep-choppy-agitated-rebound-more-coins` (from F1, F5): In a choppy, agitated market, a down day is followed by a rise over the next day that grows with the square of the day's fall measured in the coin's usual daily move over the past 60 days.
- `133-03.g1.b1.d3.b2_deep-agitated-fall-rebound` (from F2, F3, F4, F6): In an agitated market, a down day is followed by a rise over the next day that grows with the square of the day's fall measured in the coin's usual daily move over the past 60 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
