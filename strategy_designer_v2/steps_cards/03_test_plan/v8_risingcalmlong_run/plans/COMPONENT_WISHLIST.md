# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03.e2.e1.e2_volume-weighted-up-day-lean_1d
- Component: VolumeWeightedMinusMeanReturnComponent: over the last `period` (10) one-bar returns r_i = close[i]/close[i-1] - 1, i = t-period+1 .. t, outputs sum(r_i x volume[i]) / sum(volume[i]) - mean(r_i), from the close and volume columns; signed, 0 when volume is spread evenly across the returns, growing as the heaviest-volume days are the larger up days | measures: situation
