# Component wish list

One block per idea that needs components the catalogue does not have.

## 123-03_drawdown-without-climax-extends_1d
- Component: FallDiscountedByLargestVolumeRangeMultipleComponent with a `bars` "down" setting: it is (max(close[t-59..t]) − close[t]) / max(close[t-59..t]) x 100 / (1 + max(0, C − 1)). C is the largest (volume over its prior 90-day mean) x (high-low range over its prior 90-day mean range) among the down-close days (close below the prior close) of the last 20 days, and C is 0 when there is none. It reads close, high, low and volume. It grows with the depth under the high and as the biggest selling day gets smaller. | measures: comparison
