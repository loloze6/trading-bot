# Component wish list

One block per idea that needs components the catalogue does not have.

## 096-03_rejection-times-volume-decline_1d
- Component: NewHighGatedUpperWickVolumeComponent: G x (high[t] − max(open[t], close[t])) / mean(high[i] − low[i], i = t-20 .. t-1) x volume[t] / mean(volume[t-20 .. t-1]); G = 1 when high[t] > max(high[t-20 .. t-1]), else 0. It reads open, high, low, close and volume, is never negative, and grows with the shadow's length in usual daily ranges and with the day's relative volume on a new 20-day-high day | measures: situation
