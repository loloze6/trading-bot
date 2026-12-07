---
line: 7.e profitable but not proven
backtest: 110-03.e2_clustered-new-highs-continue_1d
idea tested: 110-03.e2_clustered-new-highs-continue
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5859 USD
---
## Findings
- **F1:** The book's gain tracks how close the coin closes to its 60-day closing high, not how many new highs it made. On rising-calm days the book earned 152.8 bps a day in the quartile closest to the high (95 % of those days in a position, coin's own rise 145.8 bps). In the farthest quartile it earned 4.5 bps (33 % in a position, coin −11.9 bps). The middle two quartiles earned 36.8 and 33.2 bps.
- **F2:** On the rising-calm grid, the distance of the close below its 60-day closing high predicts the excess return at several horizons: slope t 2.98 over 5 days (149 cases), t 2.99 over 10 days (74 cases) and t 3.02 over 20 days (36 cases). The tested count of new 60-day highs gives slope t 0.72 over 10 days (139 cases). The forecast itself gives t 0.80.
- **F3:** The distance-to-high effect is strongest in rising calm (5-day slope 0.316, t 2.98, 149 cases). It is weaker in rising agitated (0.126, t 1.64, 197 cases) and choppy calm (0.068, t 0.96, 100 cases), and absent in falling calm (−0.019, t −0.44, 210 cases).
- **F4:** About half of the book's mean gain on regime coin-days is the market's own rise: 19.9 of 37.2 bps. The timing part, 17.3 bps, has t 1.56 over 1,422 coin-days, so the book is mostly long a rising coin rather than timing it.
- **F5:** The gain is concentrated in two coins: ETH carries 52 % and BTC 35 %. LTC (−9 %), DOGE, ALGO and BCH lost. In the 2021 windows the book lost money (−0.048 summed) while the market part was +0.363.
- **F6:** Outside BTC and ETH the distance-to-high slope still holds over 5 days (t 2.19, 50 cases) and 10 days (t 2.35, 26 cases). Coin by coin it is positive for BTC (t 1.70), ETH (t 1.81) and XRP (t 1.81), and slightly negative for BCH and LTC on 10 to 12 cases. By year it is positive in 2016, 2017, 2020 and 2021 and negative in 2019 (t −1.43).
- **F7:** The brief's own situation, the age of a cleared old peak, could hardly be tested in these windows. Only 16 grid cases closed above their prior peak, with slope t −0.87. The book's money comes from closeness to a recent high, which the map already holds in rising calm (034-01 "rising nearness to high rises", 035-01.b1, 058-02.b1.b2.b1.b2.b1). The idea below is a restatement of that held family, not new profit.

## Ideas
- `110-03.e2.e1_calm-rise-nearness-to-high` (from F1, F2, F3, F6, F7): In a rising, calm market, the closer a coin's close is to its highest close of the past 60 days, the larger its rise over the next 5 to 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
