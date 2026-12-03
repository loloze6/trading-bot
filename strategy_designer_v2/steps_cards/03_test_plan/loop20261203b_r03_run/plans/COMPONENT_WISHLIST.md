# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-02_pullback-share-toward-mean_1d
- Component: GapToAverageGivenBackShareComponent: from high, low and close bars, H = max(high[t-19..t]) and M = mean(close[t-199..t]); outputs (H − close[t]) / (H − M) when H > M, else 0. It is 0 at the 20-day high, 1 at the 200-day mean, and grows continuously as the close gives back more of the gap. | measures: situation
