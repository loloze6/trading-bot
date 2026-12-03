# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_days-since-new-low-rise_1d
- Component: BarsSinceNewLowComponent: the bars k since the last bar whose low was below every one of its prior 30 lows (`lookback` 30, k = 0 on that bar), from the `low` column, output min(k, `max_bars`); it grows by one each day the lows hold, never negative | measures: situation

## 102-02_days-since-lowest-close-rise_1d
- Component: BarsSinceLowComponent: from closes only, k = the bars since the last bar whose close was at or below every one of its prior `lookback` (30) closes (k = 0 on that bar), capped at `max_bars`; it outputs k, so it rises by one with each bar that sets no new 30-day closing low and drops to 0 on a new low | measures: situation
