# Component wish list

One block per idea that needs components the catalogue does not have.

## 107-01_light-retest-heavy-low-shrink_1d
- Component: LowRetestVolumeShrink: j = bar of min(low[t-30..t-1]), L = low[j]; output = max(0, ln(volume[j] / volume[t])) x nearness, nearness = 1 / (1 + abs(close[t] - L) / L x 100) when close[t] >= L x (1 - band/100), else 0; reads high/low/close/volume; grows as the retest nears the low and its volume shrinks against the low day's | measures: comparison
- Component: LowBarVolumeHeaviness: j = bar of min(low[t-30..t-1]); output = volume[j] / mean(volume[j-30..j-1]); reads low and volume; grows as the low-making day traded heavier than its usual volume (a regime-rule input for "made on heavy volume") | measures: situation

## 107-02_retest-volume-below-average-rebound_1d
- Component: HeavyVolumeLowRetestProximity: with L = min(low[t-30 .. t-1]) made on bar j, H = volume[j] / mean(volume[j-19 .. j]) is how heavy the low's volume was; the output is H x 1 / (1 + D), where D = abs(close[t] - L) / L x 100, and it is 0 when close[t] is more than a band (convention 2 %) below L; it grows as the close nears the low and as the low's bar volume is heavier than usual | measures: situation

## 107-03_heavy-flush-low-retest-rebound_1d
- Component: LowDayVolumeRatio: from the bar j that set the lowest low of the last 30 bars before t (bar t excluded), returns volume[j] / mean(volume[j-20 .. j-1]); it grows as the day that made the low traded heavier than its prior 20-day average | measures: comparison
- Component: LowRetestLighterVolume: with j and L = low[j] as above, returns max(0, ln(volume[j] / volume[t])) x (1 / (1 + D)), where D = abs(close[t] − L) / L x 100; it is 0 when close[t] is more than a set band below L. It grows as bar t's close sits nearer the prior low and as its volume is lighter than the low day's | measures: situation

## 106-01.b2.d3_recent-deep-fall-holding_1d
- Component: LargestFallInWindowComponent: max over i = t-9 .. t of max(0, -(close[i]/close[i-1] - 1)) x 100, from closes only, `period` 10; 0 when no bar of the window closed down, growing linearly with the window's deepest daily fall (a `side` "down" setting of LargestScaledRiseInWindowComponent, unscaled, would do) | measures: situation
