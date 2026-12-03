# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_lower-shadow-length-rebound_1d
- Component: LowerWickComponent mean_range: (min(open[t], close[t]) − low[t]) / mean(high[i] − low[i]) over the last `base_period` (20) bars, with an `exclude_current` option, as in `UpperWickComponent` "mean_range"; reads open, high, low and close; never negative, 0 with no lower shadow, growing linearly as the shadow lengthens in mean daily ranges | measures: situation
