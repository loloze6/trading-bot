# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_closeness-to-mean-in-swings_1d
- Component: SmaProximityInUsualMoves: 1 / (1 + D), where D = max(0, (close[t] − SMA200) / SMA200 / s30) and s30 is the std (ddof 1) of the last 30 one-bar returns, from the closes; it is above 0, up to 1 at the mean, and grows as the close nears its 200-day mean | measures: comparison

## 102-02_pullback-share-toward-mean_1d
- Component: GapToAverageGivenBackShareComponent: from high, low and close bars, H = max(high[t-19..t]) and M = mean(close[t-199..t]); outputs (H − close[t]) / (H − M) when H > M, else 0. It is 0 at the 20-day high, 1 at the 200-day mean, and grows continuously as the close gives back more of the gap. | measures: situation
