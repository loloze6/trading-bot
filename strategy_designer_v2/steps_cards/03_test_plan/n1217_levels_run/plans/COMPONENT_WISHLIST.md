# Component wish list

One block per idea that needs components the catalogue does not have.

## 134-02_choppy-calm-below-range-falls_1d
- Component: OldRangeLowBreakDepthComponent: max(0, L - close[t]) / L x 100, where L = min(close[t-`gap`-`period`+1 .. t-`gap`]) (at the idea's settings, `period` 60 and `gap` 20, L = min(close[t-80 .. t-21])); reads closes only; 0 at or above the old range's low, and it grows linearly as the close sits further below it | measures: situation
