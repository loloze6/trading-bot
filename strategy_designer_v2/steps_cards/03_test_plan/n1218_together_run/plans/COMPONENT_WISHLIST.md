# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03.c2.c1_broad-rise-reverts-in-chop_1d
- Component: CoinsUpOverPeriodShareComponent: from `close` and `other_close_<k>` (the traded coin and the run's other coins with closes at t and t-`period`), the number of coins with close[t] / close[t-`period`] > 1, divided by the number of coins counted, with a "centred" form (share minus 0.5); 0 to 1, growing as more coins rose over the whole period | measures: situation

## 133-01.c2.g1_agitated-laggard-catches-up_1d
- Component: OtherCoinsMedianLagInUsualMovesComponent: (median over the other coins k with finite closes at t and t-`period` of (other_close_<k>[t] / other_close_<k>[t-`period`] − 1) − (close[t] / close[t-`period`] − 1)) / (s x sqrt(`period`)), where s is the std (ddof 1) of the coin's last `vol_period` one-bar returns, bar t's included; defaults `period` 5, `vol_period` 20; it reads `close` and the `other_close_<k>` columns, is signed, and grows positive as the coin falls further behind the others' median in its own usual moves | measures: situation
- Component: (same component, its scaling): its division by the coin's own daily swing is the idea's comparison; without that scaling the lag cannot be judged against the coin's usual move | measures: comparison

## 133-04.c2.g1_choppy-agitated-broad-move-fades_1d
- Component: OtherCoinsMedianReturn: the median, over the other coins of the run's list counted at bars t and t-`period`, of log(other_close_k[t] / other_close_k[t-`period`]), read from the `other_close_<k>` columns. The traded coin is left out, and a coin with a missing close is not counted. It is signed and grows with the size of the other coins' common move. | measures: situation

## 133-04.c2.g2_choppy-broad-rally-next-day-giveback_1d
- Component: OtherCoinsMedianReturnComponent: the median, over the other coins k of the run's list with a finite close at bars t and t-`period` (`period` 3), of other_close_k[t] / other_close_k[t-`period`] - 1, read from the `other_coins` feed's `other_close_<k>` columns (NaN when no coin counts); signed and continuous, it grows as the typical other coin's 3-day rise grows and turns negative for a broad fall | measures: situation
