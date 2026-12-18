# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03_bottom-rank-in-rally-rises_1d
- Component: three-day return rank among coins: the share of the other coins whose `period`-bar return (other_close_k[t] / other_close_k[t-period] - 1) is below the coin's own (close[t] / close[t-period] - 1), ties counting half, minus 0.5; from close and other_close_k at bars t and t-period; it falls toward -0.5 as the coin lags more of the coins | measures: comparison
- Component: share of coins up over the period: the share of the run's coins, the traded coin included, whose `period`-bar return from close and other_close_k at bars t and t-period is above 0; it grows from 0 to 1 as more coins rose over the period | measures: situation

