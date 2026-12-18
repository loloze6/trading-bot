# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03_bottom-rank-in-rally-rises_1d
- Component: three-day return rank among coins: the share of the other coins whose `period`-bar return (other_close_k[t] / other_close_k[t-period] - 1) is below the coin's own (close[t] / close[t-period] - 1), ties counting half, minus 0.5; from close and other_close_k at bars t and t-period; it falls toward -0.5 as the coin lags more of the coins | measures: comparison
- Component: share of coins up over the period: the share of the run's coins, the traded coin included, whose `period`-bar return from close and other_close_k at bars t and t-period is above 0; it grows from 0 to 1 as more coins rose over the period | measures: situation

## 133-04_top-rank-in-selloff-falls_1d
- Component: CoinPeriodReturnRankComponent: the share of the run's other coins whose `period`-bar return (log of close[t] / close[t-period], from `close` and `other_close_<k>`) is below the coin's own, ties counted half, minus 0.5; it runs from -0.5 to +0.5 and grows as the coin's 3-day return ranks higher | measures: situation
- Component: CoinsDownShareComponent: the share of the counted coins (the traded coin and the run's other coins with both closes present) whose `period`-bar return, from `close` and `other_close_<k>`, is below 0; it runs from 0 to 1 and grows as more coins fell over the period | measures: comparison

## 134-01_basket-momentum-lifts-every-coin_1d
- Component: MarketSwingScaledMoveComponent: over the traded coin and the other coins of the run's list (`close`, `other_close_<k>`), the sum of the market's daily log moves over the last `period` (20) rows, as `MarketMoveComponent` computes it. It is divided by the mean over those coins of the standard deviation (ddof 1) of each coin's `period` daily log returns times sqrt(`period`). The result is signed, about +1 for a market rise of one usual 20-day swing, and grows as the broad rise gets larger against the coins' swing over the same 20 days. | measures: situation

## 134-02_broad-rise-breadth-lifts-coin_1d
- Component: CoinsRisenOverPeriodShare: the share of coins (the traded coin and each other coin with closes at both rows) whose close[t] / close[t-period] − 1 is above 0, minus 0.5, from `close` and `other_close_<k>`; it runs from −0.5 to +0.5 and grows as more coins have risen over `period` (20) bars | measures: situation

## 133-01.c2.g1_breadth-graded-laggard-catch-up_1d
- Component: CoinsRoseOverPeriodShare: the share (0 to 1) of the run's coins, the traded coin and the other_coins feed, with close[t] / close[t-period] above 1. It counts only the coins with both closes present, reads the close columns of the coin and the other_coins feed, and grows as more coins rose over the period (period 3 here) | measures: comparison
