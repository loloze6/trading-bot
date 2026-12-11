---
line: 7.g patterns
backtest: 041-01.g1_falling-agitated-fall-rebound_1d
idea tested: 041-01.g1_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4669 USD
---
## Findings
- **F1:** The deepest fall does show a next-day rebound, but only in the tail and with no grading. Across the 395 falling-agitated bars of the explore half (ATOM 52, ETH 90, LTC 173, XMR 80), the lowest fifth of scaled one-day moves (z1 from -3.06 to -0.43) is followed by a next-day excess of +1.43 % (t 2.70, 68 cases). The next fifth (z1 from -0.42 to -0.09) gives only +0.17 % (t 0.31). Over all 338 one-day cases, the correlation of z1 with the next-day excess is only r -0.072 (t -1.33). This fits the full-data verdict's slope t of -0.22: the deeper fall does not lead to a larger rebound.
- **F2:** Inside the regime, scaled rises are not given back the next day, and neither are the middle buckets. The top fifth of z1 (0.71 to 4.33) is followed by +0.03 % (t 0.07), and the fourth fifth by +0.80 % (t 1.28). The brief's asymmetry shows only as the absence of a giveback, which is not something an idea can state.
- **F3:** Nothing in the bars before a held bar separates the book's best days from its worst. On the 176 held regime bars the book gains +0.51 % per bar before costs (t 3.32). The bars before the worst 5 % and the best 5 % of those gains look alike:
- **F4:** None of six features reaches a correlation t of 2 with the excess return at any of four horizons. The features are the one-day, 5-day and 20-day scaled moves, the 60-day drawdown, the 10/60-day volatility ratio and the close location in the day's range. The horizons are 1, 3, 5 and 10 days, on non-overlapping grids. The largest is close location at 1 day: r -0.078, t -1.56, 394 cases.
- **F5:** The weekday split stands out but is not graded and is likely chance. Friday is followed by +1.17 % (t 3.45, 55 cases) and Saturday by -1.50 % (t -2.68, 58 cases), with the other days mixed (t between -1.49 and 2.13). With about 200 cells examined, these do not stand apart from chance.
- **F6:** The largest single cells rest on 7 to 14 cases with non-monotone neighbours, so none counts as a pattern:
- **F7:** The idea's measured size cannot pay for a trade. Its unusual move is +0.27 % per case (t 0.97 over 459 days), its total move +0.35 %, against a cost of 0.34 % per trade (1.0 and 0.8 times the cost). No pattern above offers a graded move larger than this.

## Ideas
- No ideas: Across about 40 tables, no pattern stood out beyond what the number of looks would produce by chance, and none was graded. The tables covered the scaled one-, five- and twenty-day moves, the drawdown, the volatility ratio, the close location, the weekday, the year and the bars around the book's best and worst days, at horizons of 1 to 10 days. The only robust-looking cell, the deepest falls' next-day rebound (F1), is the tested idea's own tail, which the full-data verdict already found ungraded and too small against costs (F7).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
