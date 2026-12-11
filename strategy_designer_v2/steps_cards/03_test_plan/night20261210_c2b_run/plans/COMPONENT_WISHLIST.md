# Component wish list

One block per idea that needs components the catalogue does not have.

## 122-02.d1_concentrated-fall-of-real-size_1d
- Component: LegRecentFallTimesDepthInUsual3DayMoves: from closes, it takes the 60-day closing high H at bar j. When close[t] < H, it computes min(1, max(0, close[t-3] − close[t]) / (H − close[t])) x ((H − close[t]) / H) / m, where m is the mean of abs(close[i]/close[i-3] − 1) over the last 60 bars, bar t included. It is 0 otherwise. It is never negative and grows as more of the leg came in the last 3 days and as the leg gets deeper in usual 3-day moves. A tiny fall just off a fresh high reads near 0. | measures: situation

## 122-02.d2_burst-ending-a-long-leg_1d
- Component: LegAgeBeforeRecentFallComponent: from closes only, j is the most recent bar of the highest close among close[t-`period`+1 .. t] (`period` 60), and the output is max(0, t − j − `recent`) (`recent` 3), 0 at the high; it grows by one each further day the leg has run before the last `recent` days, and is combined by weight with `LegRecentFallShareComponent` (60, 3) | measures: situation
