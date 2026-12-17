# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-01_high-funding-gap-then-falls_1d
- Component: FundingGapComponent: on bar t, the mean of the hourly `funding_rate` over the last 24 hours minus its mean over the last 90 days, from the coin's funding feed, sign flipped (contrarian), in basis points; it grows as the day's funding rises further above its 90-day level and is negative when funding is below it | measures: situation

## 133-02_low-funding-gap-then-rises_1d
- Component: FundingRateGapComponent: -(mean of the hourly `funding_rate` prints over the last `short_period` hours (24, the bar's own day, aggregated from the coin's hourly funding file like the taker feeds) minus their mean over the last `long_period` hours (2160, 90 days)) x 10000. It is signed and in basis points, positive and growing as the recent funding sits further below its 90-day average, and negative when it sits above | measures: comparison
- Component: DailyMeanFundingRate feed (bar-aggregated funding): the mean of the hourly `funding_rate` prints inside each bar (on 1d bars, the day's 24 prints), instead of the last print carried forward. It grows with the day's average rate | measures: situation

## 133-06_rise-under-low-funding-squeezes_1d
- Component: FundingGapFromAverage: from the `funding_rate` feed, the mean funding rate over the last `period` (90) bars with bar t left out, minus bar t's rate, in basis points; positive when funding sits below its own average, growing linearly with the gap (negative above it) | measures: comparison

## 133-07_high-funding-demand-persists_1d
- Component: DailyMeanFundingComponent: the mean of the coin's hourly `funding_rate` prints stamped inside bar t (the feed at its own hourly resolution, not carried forward to the bar's close), in basis points; it grows as the day's funding rises | measures: situation
- Component: DailyMeanFundingGapComponent: the bar's daily mean funding (as above) minus the mean of the same daily means over the prior `period` bars (90), in basis points; signed, positive and growing as the day's funding sits further above its own 90-day average | measures: comparison
