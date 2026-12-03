# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-02_pullback-share-toward-mean_1d
- Component: GapToAverageGivenBackShareComponent: from high, low and close bars, H = max(high[t-19..t]) and M = mean(close[t-199..t]); outputs (H − close[t]) / (H − M) when H > M, else 0. It is 0 at the 20-day high, 1 at the 200-day mean, and grows continuously as the close gives back more of the gap. | measures: situation

## 104-02_three-day-range-over-swing-rise_1d
- Component: MultiDayRangeInReturnStd: (max(high[t-`period`+1..t]) − min(low[t-`period`+1..t])) / close[t] / s, s = std (ddof 1) of the `vol_period` one-bar returns close[j]/close[j-1] − 1 ending at bar t (`period` 3, `vol_period` 20); never negative, grows as the 3-day high-low stretch widens against the usual daily swing | measures: situation
