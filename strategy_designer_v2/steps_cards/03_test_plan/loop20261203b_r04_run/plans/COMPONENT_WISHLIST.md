# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_days-since-new-low-rise_1d
- Component: BarsSinceNewLowComponent: the bars k since the last bar whose low was below every one of its prior 30 lows (`lookback` 30, k = 0 on that bar), from the `low` column, output min(k, `max_bars`); it grows by one each day the lows hold, never negative | measures: situation

## 102-02_days-since-lowest-close-rise_1d
- Component: BarsSinceLowComponent: from closes only, k = the bars since the last bar whose close was at or below every one of its prior `lookback` (30) closes (k = 0 on that bar), capped at `max_bars`; it outputs k, so it rises by one with each bar that sets no new 30-day closing low and drops to 0 on a new low | measures: situation

## 103-01.e1_aged-agitated-decline-ten-day-rebound_1d
- Component: FallingAgitatedStretchAgeComponent: a signed age from closes, nonzero on every bar so that `standardise` keeps it graded. It reads +n while the close has stayed under its 200-bar SMA and the 90-bar return swing has stayed above its past 365-bar median, both for the last n bars (n = the smaller of the two run lengths). It reads -m while that joint condition has been off for m bars. Both are capped at a `max_bars` setting (365), and the value grows by one with each further day the stretch lasts. | measures: situation

## 105-01_fresh-low-agitated-rebound_1d
- Component: BarsSinceLowComponent: from the low column, k = the bars since the bar holding min(low[t-29 .. t]), most recent on a tie; outputs 30 - k, which is 30 on the day of a fresh 30-day low and falls by one each bar the low ages, down to 1 | measures: situation

## 105-02_fresh-lowest-close-rebound_1d
- Component: BarsSinceLowestCloseComponent: from closes only, k = the bars since the bar with the lowest close among closes[t-`period`+1 .. t] (`period` 30, bar t included; on a tie, the most recent). Output = max(0, `period` - k): it is 30 on the day of a fresh 30-day closing low, falls by one each day the low ages, and is near 0 when the low is almost 30 days old. It is never negative and grows as the low is fresher. | measures: comparison
