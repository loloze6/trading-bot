# Component wish list

One block per idea that needs components the catalogue does not have.

## 106-02_down-day-range-push-rebound_1d
- Component: DownDayFallInRangeComponent: max(0, close[t-1] − close[t]) / (max(high[t-19..t]) − min(low[t-19..t])), from close, high and low, 20-bar window including bar t, 0 when the range is 0; it is 0 on up and flat days and grows linearly as the day's fall covers more of the 20-day range (0 to 1 on real bars) | measures: situation
