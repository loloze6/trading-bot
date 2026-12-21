---
line: 7.d confirmed, not profitable
backtest: 133-03.g1.b1_choppy-fall-rebound-more-coins_1d
idea tested: 133-03.g1.b1_choppy-fall-rebound-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5415 USD
---
## Findings
- **F1:** Within choppy-regime down days, the rebound sits entirely in the deepest falls. Ranked by the day's fall in 60-day usual moves, the deepest fifth (mean -1.79 usual moves) is followed by a next-day excess return of +1.86 % (t 3.69, 196 cases), the second fifth (-0.88) by +1.05 % (t 2.42, 195). The three shallower fifths (-0.54, -0.29, -0.09 usual moves) give -0.84 % (t -1.51), +0.06 % (t 0.17) and -0.16 % (t -0.48).
- **F2:** The book still trades the shallow falls that carry no move. It holds an allocation of 0.61, 0.34 and 0.11 on the three shallower fifths, earning -13, +15 and +0 bps a case, against a trade cost of 0.28 %. The deep fifths pay +152 and +81 bps a case, more than 2.9 times that cost. This is why the whole idea's total move is only 0.9 times the cost and the book trails holding (Sharpe minus holding's -0.12).
- **F3:** The effect lives in the agitated part of the choppy regime. Down days in choppy agitated markets are followed by +0.64 % next-day excess (t 1.76, 343 cases), in choppy calm markets by +0.01 % (t 0.04, 428). Agitation alone is not the effect: choppy agitated up or flat days give +0.003 % (t 0.01, 395 cases).
- **F4:** The book's deepest fall, which fails its Calmar (0.43 against 0.75), happened almost entirely in calm markets. It was -33.7 % over 26 days of the regime in w13, with only 7.5 % of its coin-days agitated (36 % over all the book's days). The book held 0.47 of its value against 0.26 usually, while the coins fell 272 bps a day. On regime days that are mostly agitated the book earns 26.4 bps a day with a daily standard deviation of 186 bps. On calm days it earns 17.6 bps with 222 bps.
- **F5:** The one-day horizon is the right one. On a non-overlapping grid, signal excess is +0.24 % (t 1.31) at 1 day and +0.48 % (t 1.33) at 2 days. It turns to -0.10 % at 3 days and -0.90 % at 5 days, so a longer hold would not grow the move.

## Ideas
- `133-03.g1.b1.d1_agitated-choppy-fall-rebound` (from F3, F4): In a choppy, agitated market, a down day is followed by a rise over the next day, and the rise is larger the larger the day's fall measured in the coin's usual daily move over the past 60 days.
- `133-03.g1.b1.d2_deep-choppy-fall-rebound` (from F1, F2, F5): In a choppy market, a down day is followed by a rise over the next day that grows with the square of the day's fall measured in the coin's usual daily move over the past 60 days, so a fall of a few usual moves is followed by a large rise and a fall of a fraction of one by almost none.
- `133-03.g1.b1.d3_deep-agitated-choppy-rebound` (from F1, F2, F3, F4): In a choppy, agitated market, a down day is followed by a rise over the next day that grows with the square of the day's fall measured in the coin's usual daily move over the past 60 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
