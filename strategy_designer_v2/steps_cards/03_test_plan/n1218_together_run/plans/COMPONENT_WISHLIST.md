# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03.c1_broad-rise-fades-in-chop_1d
- Component: CoinsRisingShareOverPeriodComponent: from `other_close_<k>`, the count of other coins with close[t] / close[t-period] − 1 > 0 minus those with a fall, divided by the coins counted (period 3 here; a coin without both closes is not counted). The value runs from −1 to +1 and grows continuously as more of the run's coins rose over the same 3 days as the traded coin. | measures: situation

## 133-03.c2.c1_broad-rise-reverts-in-chop_1d
- Component: CoinsUpOverPeriodShareComponent: from `close` and `other_close_<k>` (the traded coin and the run's other coins with closes at t and t-`period`), the number of coins with close[t] / close[t-`period`] > 1, divided by the number of coins counted, with a "centred" form (share minus 0.5); 0 to 1, growing as more coins rose over the whole period | measures: situation
