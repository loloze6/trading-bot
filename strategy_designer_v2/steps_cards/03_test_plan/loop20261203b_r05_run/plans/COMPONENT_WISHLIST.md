# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_light-volume-pullback-resumes_1d
- Component: PullbackToAdvanceVolumeFade: let h be the bar of the highest high in the last 10 bars, with t the current bar. When h < t (a pullback), the output is ln( mean(volume[h-9 .. h]) / mean(volume[h+1 .. t]) ), read from the high, close and volume columns. When the close is at the high (h = t) the output is 0. It is positive and grows as the pullback days trade lighter than the advance that led to the high, and negative when they trade heavier. | measures: comparison

## 102-02_thinning-pullback-volume-rebound_1d
- Component: VolumeFadeSinceHighComponent: finds the most recent bar k whose close is the highest of the last 10 closes, then takes minus the least-squares slope of ln(volume) against the bar index over bars k .. t (0 when bar t is the high or fewer than 2 bars follow it); it reads close and volume, and grows as volume falls faster from day to day since the high | measures: comparison
