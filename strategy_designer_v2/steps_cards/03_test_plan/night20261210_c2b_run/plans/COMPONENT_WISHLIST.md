# Component wish list

One block per idea that needs components the catalogue does not have.

## 122-02.d2_burst-ending-a-long-leg_1d
- Component: LegAgeBeforeRecentFallComponent: from closes only, j is the most recent bar of the highest close among close[t-`period`+1 .. t] (`period` 60), and the output is max(0, t − j − `recent`) (`recent` 3), 0 at the high; it grows by one each further day the leg has run before the last `recent` days, and is combined by weight with `LegRecentFallShareComponent` (60, 3) | measures: situation

## 036-01.g1.e1.e2_sharp-drop-shallow-decline-rebound_1d
- Component: ScaledFallTimesDeclineShallowness: max(0, -(close[t]/close[t-3] - 1)) / s30 x 1 / (1 + max(0, -(close[t]/close[t-60] - 1) x 100)), where s30 is the ddof-1 std of the last 30 one-bar returns, read from closes only; it is 0 without a 3-day fall, grows with the fall in usual daily moves, and grows as the 60-day decline gets shallower (weight 1 at no decline) | measures: comparison
