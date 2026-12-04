# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_days-since-new-low-rise_1d
- Component: BarsSinceNewLowComponent: from the `low` column, the number of bars k since the last bar whose low was strictly below every one of its prior `lookback` lows (30), capped at `max_bars`; 0 on the bar of a new low, then rising by one each bar without a new low, so its value grows with the time the low has held | measures: situation

## 102-02_days-since-lowest-close-rise_1d
- Component: BarsSinceLowestCloseComponent: k = the number of bars since the last bar i (bar t included, k = 0 there) whose close[i] was at or below every one of its prior `lookback` (30) closes; output min(k, `max_bars`) from closes only, growing by one each bar the low holds, reset to 0 on a new closing low | measures: situation

## 105-02_fresh-lowest-close-rebound_1d
- Component: BarsSinceLowestCloseComponent: from closes only, finds k, the bars since the most recent lowest close among the last `period` (30) closes with bar t included, and outputs `period` − k (or 1 / (1 + k)); the value is largest (30) on the bar that sets the low and falls by one each day the low ages | measures: situation

## 107-02_climax-volume-quick-normalisation_1d
- Component: ClimaxVolumeReturnSpeedComponent: from volume, low and close; it finds the climax bar c in the last `window` bars (volume[c] at least `multiple` times its prior `base_period`-bar mean, and closes since c at or above low[c]). It then takes the fractional number of bars d* until volume first crossed down to its own prior `base_period`-bar mean, interpolated linearly in log volume between the bars on each side of the crossing. Its output is 1/(1+d*) once volume has returned, a continuum in (0, 1) that grows the faster the return; it is 0 outside the situation. | measures: comparison
