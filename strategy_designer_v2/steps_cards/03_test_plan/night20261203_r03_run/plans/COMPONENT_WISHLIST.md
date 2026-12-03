# Component wish list

One block per idea that needs components the catalogue does not have.

## 098-01_big-rise-high-close-giveback_1d
- Component: RiseCloseLocationComponent: max(0, (close[t]/close[t-1] − 1) / s) x (close[t] − low[t]) / (high[t] − low[t]), with s the std (ddof 1) of the last 30 one-bar returns (`vol_period` 30, bar t's included) and the location 0.5 for a zero range. It reads close, high and low, is 0 on down and flat days, and grows with the day's rise in usual moves and as the close nears the day's high (the rise-side mirror of `FallCloseLocationComponent` with `reference` "low"). | measures: situation

## 097-02_range-widening-precedes-decline_1d
- Component: MeanRelativeRangeRatio: mean of (high[i] − low[i]) / close[i] over the last 10 bars divided by the same mean over the last 90 bars, minus 1 (from the high, low and close columns); 0 when the recent ranges equal the 90-day average, rising continuously as the recent relative ranges widen, negative as they shrink | measures: situation
