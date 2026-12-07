# Component wish list

One block per idea that needs components the catalogue does not have.

## 110-01_old-peak-breakout-age-graded_1d
- Component: ClearedPeakAgeComponent: on bar t, with H = max(close[t-`period`] .. close[t-1]) and j the bar of H (the most recent one on a tie), outputs t-1-j (the bars H stood unbroken) when close[t] > H, else 0; reads closes only; continuous in the closes, zero on bars that do not clear the prior peak, and growing by one for each further day the old peak stood | measures: situation

## 110-02.e1_aged-ninety-day-high-clearance_1d
- Component: ClearedHighAgeComponent: on bar t, H = max(close[t-90 .. t-1]) and j = the bar of H (the most recent one on a tie); outputs t - j (the bars the cleared closing high had stood) when close[t] > H, else 0; from closes only; never negative, it grows by one for each further bar the old peak stood before the close cleared it | measures: comparison
