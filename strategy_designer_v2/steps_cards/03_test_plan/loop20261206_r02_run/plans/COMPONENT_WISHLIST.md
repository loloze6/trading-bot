# Component wish list

One block per idea that needs components the catalogue does not have.

## 110-01_old-peak-breakout-age-graded_1d
- Component: ClearedPeakAgeComponent: on bar t, with H = max(close[t-`period`] .. close[t-1]) and j the bar of H (the most recent one on a tie), outputs t-1-j (the bars H stood unbroken) when close[t] > H, else 0; reads closes only; continuous in the closes, zero on bars that do not clear the prior peak, and growing by one for each further day the old peak stood | measures: situation
