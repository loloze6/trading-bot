# Component wish list

One block per idea that needs components the catalogue does not have.

## 123-01_weakness-without-climax-continues_1d
- Component: ClimaxWindowMax: the largest over days i = t-19 .. t of (volume[i] / mean(volume[i-90 .. i-1])) × ((high[i] − low[i]) / mean(high[j] − low[j], j = i-90 .. i-1)), from volume, high and low; never negative, about 1 for an ordinary day, growing as the 20-day window's heaviest, widest selling day grows | measures: comparison
- Component: ClimaxModeratedFall: max(0, −(close[t] / close[t-20] − 1)) × 100 × 1 / (1 + max(0, C − 1)), C being ClimaxWindowMax (20, 90), from close, volume, high and low; 0 when the 20 days did not fall, growing with the depth of the drop and shrinking as the window's biggest selling day grows (negate for the short forecast) | measures: situation

## 123-02_weakness-far-from-climax-continues_1d
- Component: ClimaxDayAgeComponent: for each bar i of the last 60, size s(i) = volume[i] / mean(volume[i-89 .. i]) x (high[i] - low[i]) / mean(high[j] - low[j], j = i-89 .. i); output = t - (the most recent bar with the largest s), from 0 to 59, rising by one each day after the climax | measures: comparison
- Component: FallTimesClimaxAgeComponent: max(0, -(close[t] / close[t-20] - 1)) x 100 x (1 + the ClimaxDayAgeComponent value at the same settings), from closes, highs, lows and volumes; 0 when the 20 days did not fall, larger with a deeper fall and more days since the climax | measures: situation

## 123-03_drawdown-without-climax-extends_1d
- Component: LargestVolumeRangeMultipleInWindow: max over the last 20 days (optionally down-close days only) of volume[i]/mean(volume, 90 days before i) × (high[i]−low[i])/mean(high−low, 90 days before i), from volume, high, low, close; grows with the size of the biggest selling day | measures: comparison
- Component: DepthBelowHighPerClimaxSize: max(0, (H60 − close[t]) / H60 × 100) / (1 + the 20-day largest volume-times-range multiple above), from close, high, low, volume; grows with the depth under the 60-day closing high and shrinks as the recent climax gets bigger | measures: situation
