# Component wish list

One block per idea that needs components the catalogue does not have.

## 109-03_chop-thin-volume-overhead-rises_1d
- Component: VolumeAboveCloseShareComponent: sum of volume[i] over i = t-30 .. t-1 with close[i] > close[t], divided by the sum of volume[t-30 .. t-1], from the close and volume columns. It runs from 0 to 1 and grows as more of the month's volume was traded above today's close. A config would `negate` it, or offer a form "1 minus share", so the long position grows as the share shrinks. | measures: situation

## 109-04_chop-sustained-top-hold-rises_1d
- Component: MeanRangePositionComponent: mean over i = t-`avg_period`+1 .. t (`avg_period` 5) of (2 x (close[i] - L_i) / (H_i - L_i) - 1), with H_i and L_i the highest and lowest close over bars i-`period`+1 .. i (`period` 30), and 0 for a zero range; read from closes only; signed from -1 to +1, it grows as the closes of the last 5 days held nearer the top of their month's closing range | measures: situation
