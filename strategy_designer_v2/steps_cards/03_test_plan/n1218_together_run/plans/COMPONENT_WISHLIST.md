# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-01_broad-fall-coin-rebounds_1d
- Component: OtherCoinsFallShareComponent: for each other coin k with both closes present, it checks whether other_close_<k>[t] < other_close_<k>[t-`period`] (`period` 3). It outputs the number of such coins divided by the number counted, from the `other_close_<k>` columns of the `other_coins` feed. The value runs from 0 to 1 and grows as more of the run's coins fell over the period. It is NaN when no coin counts. | measures: situation

## 133-02_broad-rise-coin-pulls-back_1d
- Component: coins rising over period: the share of the traded coin and the other coins of the run's list whose return over the last `period` bars, close[t] / close[t-`period`] - 1 (from `close` and `other_close_<k>`, coins with both closes present only), is above 0, minus 0.5; -0.5 to +0.5, growing as more coins rose over the window | measures: situation

## 133-04_lone-fall-continues_1d
- Component: OtherCoinsFallShareComponent: the share of the run's other coins (other_close_k at bars t and t-`period`, coins with both closes counted) whose `period`-bar return close[t]/close[t-period]-1 is below zero; 0 to 1, rising as more coins fell over the same `period` bars (period 3 here); usable in a regime rule ("at most one half") and, negated, to grade the forecast | measures: comparison

## 133-03.c1_broad-rise-fades-in-chop_1d
- Component: CoinsRisingShareOverPeriodComponent: from `other_close_<k>`, the count of other coins with close[t] / close[t-period] − 1 > 0 minus those with a fall, divided by the coins counted (period 3 here; a coin without both closes is not counted). The value runs from −1 to +1 and grows continuously as more of the run's coins rose over the same 3 days as the traded coin. | measures: situation

## 133-03.c2.c1_broad-rise-reverts-in-chop_1d
- Component: CoinsUpOverPeriodShareComponent: from `close` and `other_close_<k>` (the traded coin and the run's other coins with closes at t and t-`period`), the number of coins with close[t] / close[t-`period`] > 1, divided by the number of coins counted, with a "centred" form (share minus 0.5); 0 to 1, growing as more coins rose over the whole period | measures: situation
