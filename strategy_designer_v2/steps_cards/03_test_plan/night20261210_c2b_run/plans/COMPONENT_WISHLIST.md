# Component wish list

One block per idea that needs components the catalogue does not have.

## 036-01.g1.e1.e2_sharp-drop-shallow-decline-rebound_1d
- Component: ScaledFallTimesDeclineShallowness: max(0, -(close[t]/close[t-3] - 1)) / s30 x 1 / (1 + max(0, -(close[t]/close[t-60] - 1) x 100)), where s30 is the ddof-1 std of the last 30 one-bar returns, read from closes only; it is 0 without a 3-day fall, grows with the fall in usual daily moves, and grows as the 60-day decline gets shallower (weight 1 at no decline) | measures: comparison
