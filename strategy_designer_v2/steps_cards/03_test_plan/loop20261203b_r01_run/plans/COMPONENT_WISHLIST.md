# Component wish list

One block per idea that needs components the catalogue does not have.

## 076-02.b1_wide-day-low-close-rebound_1d
- Component: CloseBelowDayHighPercent: (high[t] - close[t]) / close[t] x 100, from bar t's high and close; 0 with the close at the high, growing linearly as the close sits further below the day's high in percent of price (large only on a wide day closing near its low) | measures: comparison

## 106-02_down-day-range-push-rebound_1d
- Component: DownDayFallInRangeComponent: max(0, close[t-1] − close[t]) / (max(high[t-19..t]) − min(low[t-19..t])), from close, high and low, 20-bar window including bar t, 0 when the range is 0; it is 0 on up and flat days and grows linearly as the day's fall covers more of the 20-day range (0 to 1 on real bars) | measures: situation
