# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-02_pullback-share-toward-mean_1d
- Component: PullbackShareOfHighToAverageGap: from closes (optionally highs for the 20-day high), (max(close[t-19..t]) − close[t]) / (max(close[t-19..t]) − mean(close[t-199..t])), 0 when the high is at or below the mean; 0 at the 20-day high, 1 with the close at the 200-day mean, growing continuously as the pullback travels toward the mean (above 1 below it) | measures: situation
