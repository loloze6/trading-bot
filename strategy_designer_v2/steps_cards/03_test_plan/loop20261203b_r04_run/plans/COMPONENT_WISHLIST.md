# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_days-since-new-low-rise_1d
- Component: BarsSinceNewLowComponent: the bars k since the last bar whose low was below every one of its prior 30 lows (`lookback` 30, k = 0 on that bar), from the `low` column, output min(k, `max_bars`); it grows by one each day the lows hold, never negative | measures: situation

## 102-02_days-since-lowest-close-rise_1d
- Component: BarsSinceLowComponent: from closes only, k = the bars since the last bar whose close was at or below every one of its prior `lookback` (30) closes (k = 0 on that bar), capped at `max_bars`; it outputs k, so it rises by one with each bar that sets no new 30-day closing low and drops to 0 on a new low | measures: situation

## 103-01_aged-falling-agitated-stretch-rise_1d
- Component: FallingAgitatedStretchAgeComponent: from closes only, min(n_trend, n_agit) − 19 while both states hold, else 0, with a cap large enough (for example 365) not to bind on real stretches. n_trend is the run of closes below their 200-bar SMA. n_agit is the run of the 90-bar return std above its 365-bar median. The value grows by one for each further bar the coin stays in the stretch. | measures: comparison
