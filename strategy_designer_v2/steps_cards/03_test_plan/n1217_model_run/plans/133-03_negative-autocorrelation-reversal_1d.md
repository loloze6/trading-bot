---
idea: 133-03_negative-autocorrelation-reversal
brief: 133_rolling-autocorrelation-sign-persists
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6a88efaa337f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the 60-day lag-one autocorrelation of daily returns is negative -> kept: the component's weight max(0, −ρ) is zero when ρ ≥ 0 and grows as ρ becomes more negative.
- Comparison: the reversal is larger the more negative ρ and the larger the last day's move -> kept: the forecast is the last day's move in usual moves times the depth of ρ.
- Outcome: the next day moves against the last day's direction -> kept: long after a down day, short after an up day, judged on the next 1-day return.
- Verdict transfer: yes: the forecast is exactly the idea's bet, fitted on past bars only, over the idea's one-day horizon.
Forecast: One component, AutocorrelationWeightedScaledReversalComponent with a 60-day window. On each day it takes the day's return divided by the 60-day standard deviation of daily returns. It multiplies that by max(0, −ρ), where ρ is the lag-one autocorrelation of the last 60 daily returns. It then flips the sign, so it bets against the last day's move. The forecast is exactly 0 whenever ρ ≥ 0 or the day is flat. It is positive (long) after a down day and negative (short) after an up day. Its size grows smoothly with the day's move in usual moves and with how negative ρ is. The value is standardised over its 60 past values (window 60, min_periods 20). No regime and no dead zone are applied; both sides are allowed.
Config: 133-03_negative-autocorrelation-reversal_1d_config.json
Criterion:
- Horizon: 1 bar
- Main measure: Use every bar with a non-zero forecast. Each bar gives one value: forecast/10 × (close[t+1]/close[t] − 1 − the coin's mean daily return over all its windows). Returns stay within one window. Take the mean of these values and its t, with the values of one day summed across coins into one case. This is the gain that grows with the position, measured against holding the coin, before costs.
- Supporting check: Rank the non-zero-forecast bars by |forecast| and split them into a top half and a bottom half. The mean of sign(forecast) × excess next-day return must be higher in the top half than in the bottom half.
- Confirm: The main mean is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The main mean is below 0 with t ≤ −2.
- Inconclusive: Any t between −2 and 2 is inconclusive. So is t ≥ 2 when the supporting check fails. The test needs at least 300 non-zero-forecast bars falling on at least 100 distinct days; with fewer, the result is inconclusive.
