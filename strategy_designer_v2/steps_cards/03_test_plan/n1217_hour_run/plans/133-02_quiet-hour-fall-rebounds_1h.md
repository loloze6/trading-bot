---
idea: 133-02_quiet-hour-fall-rebounds
brief: 133_quiet-hours-moves-reverse-in-session
data-instruments: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX
data-bar: 1h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6805026a1aa8
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin fell during its habitually quietest hours, by their own volume -> adapted: "after the quiet-hour fall" becomes "while in the run of quiet hours", which are the hours whose 30-day slot volume is below the median hour. The fall is measured in usual one-bar moves, and the forecast is zero on every other bar.
- Comparison: a larger quiet-hour fall against a smaller one -> kept: the forecast grows with the size of the fall.
- Outcome: price climbs back over the next eight busy hours -> adapted: the gain is counted over the 8 hourly bars after each quiet bar, which on earlier quiet bars can include the last quiet hours of the run.
- Verdict transfer: yes: the forecast is non-zero only after quiet-hour falls and grows with them, and a long held 8 bars earns exactly the claimed rebound.
Forecast: The forecast is built from QuietStretchFallInUsualMovesComponent with days 30, step 24 and vol_period 168. It finds the hours whose average volume over the last 30 days is below the median hour's. While the current bar is one of those quiet hours, it reads the fall of the run of quiet bars ending now, in usual one-bar moves from the last week. It is standardised over its own last 500 values. The forecast is long and grows with the depth of the quiet-hour fall. It is zero on busy hours and on quiet runs that did not fall, and it is never negative. Each rise in the forecast is a bet held for 8 bars, so the long carries into the busy session.
Config: 133-02_quiet-hour-fall-rebounds_1h_config.json
Criterion:
- Horizon: 8 bars
- Main measure: The unusual move per case. A case is a bet: a rise of the forecast of at least 2 points, read once per non-overlapping 8-bar grid cell. For each case, take the coin's return over the next 8 bars from the signal bar's close and subtract the coin's normal 8-bar drift over all windows. The mean is tested with a t that counts each day's cases as one piece of evidence.
- Supporting check: Across cases, the Spearman correlation between the forecast at the signal bar and that unusual move is above 0.
- Confirm: The mean unusual move is positive with t ≥ 2, and the correlation is above 0.
- Reject: The mean unusual move is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a confirming t whose correlation is 0 or below. The test needs at least 300 cases spread over at least 100 distinct days; fewer is inconclusive.
