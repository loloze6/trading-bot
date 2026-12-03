# Component wish list

One block per idea that needs components the catalogue does not have.

## 102-02_pullback-share-toward-mean_1d
- Component: GapToAverageGivenBackShareComponent: from high, low and close bars, H = max(high[t-19..t]) and M = mean(close[t-199..t]); outputs (H − close[t]) / (H − M) when H > M, else 0. It is 0 at the 20-day high, 1 at the 200-day mean, and grows continuously as the close gives back more of the gap. | measures: situation

## 103-02.d1.e1.d1_wide-day-with-strong-momentum_1d
- Component: RangeInReturnStdTimesRiseComponent: (high[t] − low[t]) / close[t] / s20, with s20 the ddof-1 std of the last 20 one-bar returns close[j]/close[j-1] − 1 (bar t's included), times max(0, close[t]/close[t-20] − 1) x 100, from high, low and close; 0 after a 20-day fall, and it grows with the day's range in usual moves and with the 20-day rise | measures: comparison

## 103-02.d1.e1.d2_wide-day-scaled-by-trend_1d
- Component: RangeTimesExcessTrendReturn: computes (high[t] − low[t]) / close[t] / s20 × max(0, (close[t]/close[t-20] − 1) / m − 1), where s20 is the std (ddof 1) of the last 20 one-bar returns, and m is the mean of abs(close[i]/close[i-20] − 1) over the last 365 bars. It reads high, low and close. It is 0 when the 20-day rise is at or below one usual 20-day move, and it grows with the day's range in usual moves and with the excess rise. | measures: comparison

## 104-02_three-day-range-over-swing-rise_1d
- Component: MultiDayRangeInReturnStd: (max(high[t-`period`+1..t]) − min(low[t-`period`+1..t])) / close[t] / s, s = std (ddof 1) of the `vol_period` one-bar returns close[j]/close[j-1] − 1 ending at bar t (`period` 3, `vol_period` 20); never negative, grows as the 3-day high-low stretch widens against the usual daily swing | measures: situation
