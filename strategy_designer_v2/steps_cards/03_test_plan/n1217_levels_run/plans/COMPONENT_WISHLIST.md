# Component wish list

One block per idea that needs components the catalogue does not have.

## 134-02_choppy-calm-below-range-falls_1d
- Component: OldRangeLowBreakDepthComponent: max(0, L - close[t]) / L x 100, where L = min(close[t-`gap`-`period`+1 .. t-`gap`]) (at the idea's settings, `period` 60 and `gap` 20, L = min(close[t-80 .. t-21])); reads closes only; 0 at or above the old range's low, and it grows linearly as the close sits further below it | measures: situation

## 133-01.b1.b2.g1_broken-shelf-of-lows-continues_1d
- Component: SwingLowsBrokenCount: from high/low/close over the last 90 bars, it counts the confirmed swing lows i (low[i] strictly below the lows of the 2 bars on each side) with close[t-5] >= low[i] > close[t]. The output is 0 when no such low exists and grows by one for each further swing low broken in the last 5 bars. A graded form sums each broken low's depth below it in usual one-bar moves. | measures: situation
- Component: SwingLowsBrokenCount (same component, used as the size of the short) | measures: comparison
