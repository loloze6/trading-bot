---
idea: 133-02_positive-autocorrelation-continuation
brief: 133_rolling-autocorrelation-sign-persists
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's rolling 60-day lag-one autocorrelation of daily returns is positive -> kept: a regime rule holds positions only while the 60-pair correlation of each daily return with the next is above 0, fitted on past bars only.
- Comparison: none -> kept
- Outcome: the next day moves the same way as the last day, more so with a higher coefficient and a larger last move -> kept: the forecast is the coefficient times the last day's return in its 60-day standard deviations (centred on the 60-day mean), held 1 day.
- Verdict transfer: yes: the book bets the last day's direction only when the fitted coefficient is positive, sized by the coefficient and the move, so its next-day directional gain is the idea's claim.
Forecast: A regime detector computes the Pearson correlation of each daily return with the next daily return over the last 60 pairs (`SignalPredictivePowerComponent`, momentum, return_period 1, horizon 1, corr_lookback 60). The latest pair ends at today's close. The book is flat whenever that correlation is 0 or below. Inside the regime, one component (`PastPredictivePowerWeightedCompositeComponent`, weighting "single", signal "momentum", return_period 1, horizon 1, corr_lookback 60, z_window 60) outputs w × z. Here w is the same fitted coefficient, which is positive in the regime, and z is today's return in its 60-day standard deviations. This value is standardised over its past 60 values (target 10). The forecast is long after an up day and short after a down day. Its size grows with the coefficient and with the size of the day's move, and it is near 0 for a tiny move or a coefficient just above 0.
Config: 133-02_positive-autocorrelation-continuation_1d_config.json
Criterion:
- Horizon: 1 bar
- Main measure: On in-regime bars with a non-zero forecast, the next day's return minus the coin's mean daily return over all windows, signed by the forecast and weighted by |forecast|. The measure is its weighted mean, with a t computed with the cases of one day summed together. Each 1-day return counts once.
- Supporting check: The same signed excess return has a higher mean on the top third of bars by |forecast| than on the bottom third (top minus bottom > 0).
- Confirm: The weighted mean is positive with t ≥ 2, and the top-third minus bottom-third difference is above 0.
- Reject: The weighted mean is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with the check failing. At least 500 in-regime cases on at least 200 distinct days are required; with fewer, the result is inconclusive.
