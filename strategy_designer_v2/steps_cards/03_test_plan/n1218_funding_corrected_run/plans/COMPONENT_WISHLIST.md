# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-01_high-funding-precedes-decline_1d
- Component: FundingRateDeviationComponent: the last `period` bars' mean of `funding_rate` (default 1) minus its mean over the prior `base_period` bars (90, bar t excluded), in basis points, optionally divided by the base window's standard deviation (a z-score form); signed, 0 at the usual level, growing as the day's funding rises above its 90-day mean, with `negate` for the contrarian reading | measures: comparison

## 133-02_low-funding-precedes-rise_1d
- Component: FundingDeviationFromMean: last day's funding minus the mean of the prior 90 days' funding, from the `funding_rate` feed, in basis points (sign flipped so it is positive and grows as funding falls further below its usual level), 0 at the usual level | measures: comparison

## 133-05.g1_funding-below-own-norm-rises_1d
- Component: FundingRateZScoreComponent: on each bar, (funding_rate[t] - mean of funding_rate over the last 60 rows) / std (ddof 1) of funding_rate over the same rows, sign flipped so it is positive when funding sits below its usual level; reads the `funding_rate` feed only; grows continuously as funding falls further below its 60-day average, measured in its own 60-day swings (0 when std is 0, NaN on a NaN row) | measures: comparison

## 133-05.g2_extreme-funding-either-way-rises_1d
- Component: FundingRateDeviationZComponent: abs(funding_rate[t] − mean(funding_rate[t-59..t])) / std (ddof 1) of funding_rate[t-59..t], from the `funding_rate` feed column; never negative, 0 when funding sits at its 60-day mean, growing with its distance from that mean in usual swings, on either side | measures: situation
