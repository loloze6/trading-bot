---
idea: 137-02_deep-heavy-breakout-delayed-follow
brief: 137_deep-heavy-day-high-breakout-continues
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 1a0820ac9efd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 4-hour bar closes above the coin's highest price of the previous 24 hours -> kept: the component is exactly 0 unless close[t] is above max(high[t-6..t-1]), so the book is flat outside the breakout.
- Comparison: the rise grows with clearance in mean 5-day 4h ranges times volume against the past 5 days' bars, both together -> kept: the component is that product, with 30-bar bases that exclude bar t.
- Outcome: the price rises from 4 to 12 hours after the close -> kept: the bet is held for 3 bars, read on the 3-bar return from the breakout close.
- Verdict transfer: yes: the forecast is the idea's own product, nonzero only on breakout bars and long only, so its 3-bar result is the idea's result.
Forecast: The forecast uses one component, BreakoutInMeanRangesVolumeRatioComponent, with period 6, base_period 30 and volume_period 30. On 4h bars that is the prior 24h high, the prior 5-day mean bar range and the prior 5-day mean volume. Its raw value is max(0, close − prior 24h high) / mean bar range × volume / mean volume. It is standardised over its past 60 values (min_periods 20). It is 0 on every bar that does not close above the prior 24h high. On a breakout bar it is positive, and it grows continuously with depth and volume together: a deep-only or heavy-only break gives a smaller value. It is never negative, so the book is long only. No regime is used, because the component itself is 0 outside the situation.
Config: 137-02_deep-heavy-breakout-delayed-follow_4h_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 3 bars
- Main measure: Cases are the bets: bars where the forecast rises by at least 2 points, read once per 3-bar grid cell of each window. For each case, take the coin's return from close[t] to close[t+3] minus the coin's mean 3-bar return over all its windows. The measure is the mean of this excess return weighted by the forecast at entry. Its t is computed with the cases of one day summed together.
- Supporting check: Rank the cases by forecast within all cases. The mean excess 3-bar return of the top third, minus that of the bottom third, must be above 0.
- Confirm: The forecast-weighted mean excess 3-bar return is positive with t ≥ 2, and the top-third minus bottom-third difference is above 0.
- Reject: The forecast-weighted mean excess 3-bar return is negative with t ≤ -2 (the breakouts give back over the half day).
- Inconclusive: Any t between -2 and 2 is inconclusive, and so is t ≥ 2 when the top-third minus bottom-third difference is not above 0. The minimum is 100 separate days with cases across all coins and windows; with fewer, the result is inconclusive.
