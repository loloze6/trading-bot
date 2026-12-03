# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_long-lower-shadow-rise_1d
- Component: LowerWickMeanRange: (min(open[t], close[t]) − low[t]) / mean(high[i] − low[i], i = t-19 .. t), from the open, high, low and close columns (a `LowerWickComponent` `relative_to` "mean_range" with `base_period` 20, mirroring `UpperWickComponent`); 0 with no lower shadow, growing linearly as the shadow lengthens against the 20-day mean range | measures: situation
