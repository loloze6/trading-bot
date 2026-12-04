# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_days-since-new-low-rise_1d
- Component: BarsSinceNewLowComponent: from the `low` column, the number of bars k since the last bar whose low was strictly below every one of its prior `lookback` lows (30), capped at `max_bars`; 0 on the bar of a new low, then rising by one each bar without a new low, so its value grows with the time the low has held | measures: situation

## 107-01_climax-volume-fade-rebound_1d
- Component: ClimaxVolumeFadeComponent: from volume, close and low, find c, the bar in t-4 .. t-1 with the largest ratio volume[c] / mean(volume[c-20 .. c-1]). Require that ratio to be at least a set multiple (brief's "far above"; convention 2) and min(close[c+1 .. t]) >= low[c]. Output ln(volume[c] / mean(volume[c+1 .. t])) clipped at 0, else 0. It grows as volume since the climax shrinks. | measures: situation
- Component: ClimaxVolumeMultiple: from volume, the largest volume[i] / mean(volume[i-20 .. i-1]) over i = t-4 .. t, with the bar of that maximum. Continuous, it grows with the climax's size. It serves as a regime measure for "far above its 20-day average within the last five days". | measures: comparison

## 102-02_days-since-lowest-close-rise_1d
- Component: BarsSinceLowestCloseComponent: k = the number of bars since the last bar i (bar t included, k = 0 there) whose close[i] was at or below every one of its prior `lookback` (30) closes; output min(k, `max_bars`) from closes only, growing by one each bar the low holds, reset to 0 on a new closing low | measures: situation

## 107-02_climax-volume-quick-normalisation_1d
- Component: ClimaxVolumeMultiple: the largest volume[i] / mean(volume over the 20 bars before i) among the last K bars (for example 10), from volume; it grows as the recent climax gets heavier against its own 20-day average. | measures: situation
- Component: ClimaxLowHoldMargin: the climax bar j is the most recent of the last K bars with the largest volume multiple. The output is max(0, min(low[j+1..t]) − low[j]) / low[j] x 100 (or in usual moves), and 0 once any later low breaks low[j]; from volume, low and close. It grows as the price holds further above the climax low. | measures: situation
- Component: ClimaxVolumeFadeSpeed: for that climax bar j, d = the number of bars after j until volume first closes at or below its 20-day mean. The output is 1 / (1 + d), or 0 while volume has not yet returned. It is read from volume and grows as the fade is faster (fewer days back to the average). | measures: comparison

## 105-01_fresh-low-agitated-rebound_1d
- Component: BarsSinceLowComponent: max(0, `max_bars` − k), where k is the number of bars since the bar holding the lowest `low` of the last `period` bars (bar t included; k = 0 when bar t sets it). It reads `low` only, defaults `period` 30 and `max_bars` 30. It is largest on the day of a fresh 30-day low, falls by one each day after it, and is 0 once the low is `max_bars` days old | measures: situation

## 105-02_fresh-lowest-close-rebound_1d
- Component: BarsSinceLowestCloseComponent: from closes only, finds k, the bars since the most recent lowest close among the last `period` (30) closes with bar t included, and outputs `period` − k (or 1 / (1 + k)); the value is largest (30) on the bar that sets the low and falls by one each day the low ages | measures: situation
