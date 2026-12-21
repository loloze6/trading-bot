---
idea: 133-01_fitted-autocorrelation-next-day-forecast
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
- Situation: the last one-day return and the rolling 60-day lag-one autocorrelation of returns, fitted on past bars -> kept: the 60-day correlation of each return with the next, times the last move measured as its z-score over 60 days. The window mean is near zero, so the z-score keeps the move's direction and its size in usual moves.
- Comparison: positive fitted coefficient against negative, judged on whether the next move follows or reverses the last -> kept: the sign of the coefficient times the sign of the last move sets the side.
- Outcome: the next day's return has that sign and grows with the coefficient's size and the last move's size -> kept: the next-day return, either side, judged against the forecast's size.
- Verdict transfer: yes: the forecast is the coefficient times the last move, fitted on past bars only, so a confirm or reject of its next-day gains is a confirm or reject of the idea.
Forecast: The forecast uses one component, PastPredictivePowerWeightedCompositeComponent with weighting "single" and signal "reversal". - Its reversal signal is minus the last daily return (reversal_period 1). - Its weight w is the Pearson correlation of that signal with the next day's return, over the last 60 pairs (corr_lookback 60, horizon 1). This equals minus the 60-day lag-one autocorrelation. - It multiplies w by the z-score of the signal over 60 days (z_window 60). The output is the autocorrelation times the last return in usual moves. - The forecast is long when the coefficient and the last move have the same sign, short when they differ, and near zero when either is near zero. Its size grows with both. - It is standardised over its 60 past values (60/20), with no regime, in any market, on both sides.
Config: 133-01_fitted-autocorrelation-next-day-forecast_1d_config.json
Criterion:
- Horizon: 1 bar
- Main measure: The slope of the coin's next-day return, minus its mean daily return over all windows, on the bar's forecast. It is pooled over all coins and all bars with a non-zero forecast, inside windows, with its t.
- Supporting check: The same slope is positive in at least 7 of the 12 coins.
- Confirm: The pooled slope has t >= 2 and the supporting check passes.
- Reject: The pooled slope has t <= -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is t >= 2 with the check failing. At least 1,000 bars with a non-zero forecast are needed, over at least 8 coins.
