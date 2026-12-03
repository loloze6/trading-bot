# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-01_lower-shadow-length-rebound_1d
- Component: LowerWickComponent mean_range: (min(open[t], close[t]) − low[t]) / mean(high[i] − low[i]) over the last `base_period` (20) bars, with an `exclude_current` option, as in `UpperWickComponent` "mean_range"; reads open, high, low and close; never negative, 0 with no lower shadow, growing linearly as the shadow lengthens in mean daily ranges | measures: situation

## 102-02_intraday-fall-recovery-share_1d
- Component: OpenToLowRecoveryShare: (close[t] − low[t]) / (open[t] − low[t]) when open[t] > low[t], else 0, from open, low and close of bar t, between 0 and 1 on real bars when the close is under the open (above 1 if it closes above the open, optionally capped at 1); it grows as the close wins back more of the day's fall from its open | measures: situation

## 102-03_range-low-sweep-reclaim_1d
- Component: ReclaimedPriorLowPierceDepthInMeanRanges: from high, low and close, with L = min(low[t-20 .. t-1]) and bar t excluded. When close[t] >= L, it outputs max(0, L − low[t]) / mean(high[i] − low[i], i = t-20 .. t-1); otherwise 0. It is 0 when the low does not pierce L or the close stays under L, and it grows linearly as the pierce deepens in average daily ranges. | measures: comparison

## 076-02.b1_wide-day-low-close-rebound_1d
- Component: CloseBelowDayHighPercent: (high[t] - close[t]) / close[t] x 100, from bar t's high and close; 0 with the close at the high, growing linearly as the close sits further below the day's high in percent of price (large only on a wide day closing near its low) | measures: comparison

## 103-01.d2_sharp-drop-extending-decline-rebound_1d
- Component: ScaledFallTimesPriorDeclineComponent: max(0, −(close[t]/close[t-1] − 1) / m) × (1 + max(0, −(close[t-1]/close[t-6] − 1)) / u), from closes only. m is the mean of abs one-bar returns over the last 20 bars. u is the mean of abs 5-bar returns over the same 20 bars, ending at t-1. The value is 0 on up or flat days. It grows with the day's fall in usual daily moves, and is amplified by the prior 5-day fall in usual 5-day moves. | measures: comparison
