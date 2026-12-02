---
idea: 093-01_rising-wide-bar-continuation
brief: 093_rising-market-wide-4h-bar-lift
data-instruments: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d0296c609f21
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: in a rising market, a 4h bar's high-to-low range is wide -> kept: the profile "rising" holds the book flat elsewhere, and inside it the bar's range is measured as stated.
- Comparison: the bar's range against the coin's average 4h range over the past 14 days -> kept: the range divided by the mean bar range over 84 bars (bar t included).
- Outcome: the coin rises over the next day, more the wider the bar, whichever way it closed -> kept: a long position sized by the range ratio and held 6 bars, with no use of the close direction.
- Verdict transfer: yes: the test measures the idea's own ratio inside its own profile against the next-day return, so a confirm or a reject carries over to the idea.
Forecast: One component, `RangeCompressionRatioComponent` with `short_period` 1, `long_period` 84, `exclude_current` 0, `base` "mean_bar_range" and `form` "width". It equals bar t's high minus low divided by the mean high-minus-low of the last 84 bars (14 days of 4h bars), bar t included. It is always positive and about 1 on an average bar. It is standardised over its past 84 values (window 84, min_periods 21), so an average-width bar gives about +10 and a bar twice its usual width gives about +20, the cap. The forecast is therefore long only and grows linearly with the bar's width against its usual range. It does not use the close direction. It is never negative. The profile code holds the book flat outside rising markets.
Config: 093-01_rising-wide-bar-continuation_4h_config.json
Regime: rising (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 6 bars
- Main measure: On each window's non-overlapping 6-bar grid, take every bar with a forecast above 0. Measure the slope, by least squares, of the coin's next 6-bar return minus its normal drift (the coin's mean 6-bar return over all windows) against the forecast, with its t.
- Supporting check: The cases in the top fifth by forecast have a mean 6-bar return minus normal drift above 0.
- Confirm: The slope is positive with t ≥ 2, and the supporting check passes.
- Reject: The slope is negative with t ≤ -2.
- Inconclusive: Any slope with t between -2 and 2 is inconclusive. A positive slope with t ≥ 2 whose top fifth has a mean at or below 0 is also inconclusive. The test needs at least 200 grid cases, with at least 40 in the top fifth; with fewer it is inconclusive.
