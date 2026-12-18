---
idea: 136-01_saturday-rise-repeats
brief: 136_own-saturday-strength-persists
data-instruments: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's average Saturday return over the past eight weeks, against its usual daily move -> kept: on each Friday bar, the mean of the coin's last eight Saturday returns, each in usual 20-day daily moves.
- Comparison: the coin's usual daily move -> kept: each Saturday return is divided by the 20-day daily-return standard deviation at that time.
- Outcome: the next Saturday's rise, Friday close to Saturday close, larger the larger the average -> kept: a position is taken only at Friday's close and held for 1 bar.
- Verdict transfer: yes: the forecast is the idea's own graded quantity, held only over the next Saturday, so a confirm or a reject transfers to the idea.
Forecast: The forecast is non-zero only on Friday bars, where the weekday of the coming bar is Saturday. Weekday 5 is the regime: every other bar is flat. On a Friday bar it averages eight components with equal weights. Each component is VolatilityScaledReturnComponent with period 1 and vol_period 20, at lags 6, 13, 20, 27, 34, 41, 48 and 55. These are the Friday-close-to-Saturday-close returns of the last eight Saturdays, each in usual daily moves. Each component is standardised over its past 80 values, so all eight share one scale and the forecast is the coin's mean scaled Saturday return. The forecast is positive and grows with stronger recent Saturdays, and negative when recent Saturdays fell. It is graded with no dead zone, because the idea is a steady relation. It is held for one bar.
Config: 136-01_saturday-rise-repeats_1d_config.json
Criterion:
- Horizon: 1 bar
- Main measure: On every Friday bar with a non-zero forecast, compute the position held after the bar's trade x (Saturday's return minus the coin's mean daily return over all windows). Take the mean, with its t computed with each Friday's coin cases summed as one piece of evidence.
- Supporting check: Regress the coin's Saturday return, minus the mean Saturday return of all 12 coins that same day, on the Friday forecast. The slope must be positive. This removes the Saturday premium shared by all coins.
- Confirm: The main mean is positive with t >= 2.0 and the supporting slope is positive with t >= 2.0.
- Reject: The main mean is negative with t <= -2.0. Recent strong Saturdays are then followed by weaker ones, against the idea.
- Inconclusive: Any other result, including t between -2 and 2 on the main measure, or a main confirm whose supporting slope has t below 2. The test needs at least 200 distinct Fridays and 1,500 coin-Friday cases.
