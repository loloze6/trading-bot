---
idea: 094-01_rising-narrow-bar-fade
brief: 094_rising-market-quiet-bar-lag
data-instruments: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: d0296c609f21
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: a 4-hour bar's high-low range in a rising market, judged by how narrow it is -> kept: the bar's range against its 14-day (84-bar) mean bar range; the rising market is the brief's profile, which code adds.
- Comparison: the coin's average 4-hour range over the past 14 days -> kept: the mean high-low range of the last 84 bars, bar t included.
- Outcome: a weaker coin return over the next day the narrower the bar -> adapted: "the narrower" is graded, with a short position that grows with narrowness and is judged against the coin's normal drift over 6 bars.
- Verdict transfer: yes: the forecast is the idea's narrowness measure inside the rising profile, and the criterion tests whether the next-day return falls further below drift as the forecast deepens.
Forecast: Inside the rising profile, the forecast is short only and graded by how narrow the bar is. - The indicator is RangeCompressionRatioComponent with `short_period` 1, `long_period` 84, `base` "mean_bar_range" and `form` "compression". Its value is 1 minus bar t's range divided by the mean bar range of the last 84 bars (14 days). It is positive when the bar is narrower than usual and nears 1 for a bar with almost no range. - The value is standardised over its 84 past values, then negated, then clipped at 0. - The forecast is 0 on bars as wide as usual or wider. It is negative on narrower bars and grows more negative the narrower the bar, up to -20. - Outside the rising profile the code keeps the book flat.
Config: 094-01_rising-narrow-bar-fade_4h_config.json
Regime: rising (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 6 bars
- Main measure: The slope of the coin's 6-bar forward return minus its normal 6-bar drift on the forecast. - The drift is the coin's mean over all its windows. - The bars used are in-profile bars (where `narrow` is recorded) on a non-overlapping 6-bar grid in each window. - The fit is pooled least squares, with the t clustered by day.
- Supporting check: On grid bars with forecast < 0, the mean excess 6-bar return (return minus normal drift) is below 0.
- Confirm: The slope's t is 2 or more (lower returns at more negative forecasts) and the supporting check passes.
- Reject: The slope's t is -2 or less, or the mean excess return on forecast < 0 bars is above 0 with a t of 2 or more.
- Inconclusive: Any other result is inconclusive, including a slope t between -2 and 2. The test also needs at least 100 grid bars with forecast < 0 on at least 5 coins; with fewer it is inconclusive.
