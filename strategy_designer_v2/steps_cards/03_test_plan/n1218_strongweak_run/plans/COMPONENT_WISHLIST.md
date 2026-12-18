# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03_top-gainer-rank-rises_1d
- Component: CoinPeriodReturnRankComponent: from `close` and `other_close_<k>`, the share of the other coins whose `period`-bar log move (7) is below the coin's own (a tie counts half), minus 0.5; a coin with no close at either end does not count. It runs from -0.5 (the coin is last) to +0.5 (the coin is first) and grows as the coin nears the top of the 7-day ranking. | measures: situation

## 133-04_bottom-loser-rank-falls_1d
- Component: CoinPeriodReturnRankComponent: the share of the run's other coins whose `period`-bar return close[t]/close[t-period]-1 is below the coin's own, ties counted half, minus 0.5; read from `close` and `other_close_<k>` over bars t-period..t; runs from -0.5 at the bottom of the ranking to +0.5 at the top, falling as the coin ranks lower | measures: situation
