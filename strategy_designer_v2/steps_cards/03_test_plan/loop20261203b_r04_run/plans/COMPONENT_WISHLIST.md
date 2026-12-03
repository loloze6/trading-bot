# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_days-since-new-low-rise_1d
- Component: BarsSinceNewLowComponent: the bars k since the last bar whose low was below every one of its prior 30 lows (`lookback` 30, k = 0 on that bar), from the `low` column, output min(k, `max_bars`); it grows by one each day the lows hold, never negative | measures: situation
