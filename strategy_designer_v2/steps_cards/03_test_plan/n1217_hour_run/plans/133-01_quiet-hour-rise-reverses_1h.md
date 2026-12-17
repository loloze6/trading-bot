---
idea: 133-01_quiet-hour-rise-reverses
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
- Situation: a rise of the coin during its habitually quietest hours of the day -> kept: the summed log return of the last 24 hours' quiet slots, the slots whose 30-day mean volume is below the median hour's.
- Comparison: the larger the quiet-hour rise, the larger the fall -> kept: the short position is graded by the size of the quiet-hour rise.
- Outcome: price falls back over the next eight busy hours -> adapted: "after" becomes "while": a short is held only while the coming hour is habitually busy, each bet kept 8 bars.
- Verdict transfer: yes: the forecast is short only in the busy hours after a quiet-hour rise, sized by that rise, so its 8-hour result confirms or rejects the idea itself.
Forecast: The regime detector reads `HourVolumeProfileComponent` (days 30, step 24, lag -1). This is the coming hour's habitual volume over the mean hour of the last 30 days. When it is at least 1, the coming hour is busy and the bar is in `mean_reversion`; otherwise the bar is `unknown`, which is flat. Inside the busy hours the forecast is `QuietHourLogReturnComponent` (days 30, step 24): the sum of the last 24 hours' returns taken in the quiet slots only. It is standardised over its past 500 values, negated, and clipped at 0. The forecast is short when the quiet hours rose, and zero when they fell or were flat. Its size grows linearly with the quiet-hour rise. During a busy session the last 24 bars hold the same quiet bars, so the forecast stays steady. The bet is opened at the first busy hour and held 8 bars.
Config: 133-01_quiet-hour-rise-reverses_1h_config.json
Criterion:
- Horizon: 8 bars
- Main measure: For each case (a short bet: the forecast falling by at least 2 points, read once per 8-bar grid cell), take the coin's 8-bar return from the signal bar's close. Subtract the coin's normal 8-bar drift over all windows, and count it in the short direction. Take the mean over the cases, with t computed on cases summed per day, before costs.
- Supporting check: The cases are split at the median of |forecast|. The mean unusual move of the larger half must exceed that of the smaller half.
- Confirm: The main measure's mean is above 0 with t ≥ 2, and the larger-forecast half's mean is above the smaller half's.
- Reject: The main measure's mean is below 0 with t ≤ -2, meaning quiet-hour rises continue up through the busy hours.
- Inconclusive: Any t between -2 and 2, or a confirming t whose size check fails. At least 100 distinct days with cases, all coins together; fewer is inconclusive.
