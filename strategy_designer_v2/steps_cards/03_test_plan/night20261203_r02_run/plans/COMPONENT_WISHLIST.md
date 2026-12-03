# Component wish list

One block per idea that needs components the catalogue does not have.

## 097-03_rise-times-close-height-fade_1d
- Component: RiseCloseLocationInMeanRanges: max(0, close[t] − close[t-1]) / mean(high[i] − low[i], i = t-30 .. t-1) x (close[t] − low[t]) / (high[t] − low[t]), from close, high and low (location 0.5 for a zero range); it is 0 on down and flat days, and grows linearly with the rise in prior 30-day mean daily ranges and as the close nears the day's high (the up-side mirror of `FallCloseLocationComponent` "mean_bar_range", `exclude_current` 1) | measures: situation
