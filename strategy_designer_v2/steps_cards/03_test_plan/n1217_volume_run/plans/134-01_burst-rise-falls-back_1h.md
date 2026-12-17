---
idea: 134-01_burst-rise-falls-back
brief: 134_intraday-volume-concentration-separates-forced-flow
data-instruments: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM
data-bar: 1h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 24-hour rise with most of the day's volume in its one or two busiest hours -> kept: a regime holds the book only when the top-2-hour share of the last 24 hours' volume is at least 0.5 and the 24-bar return is above 0.
- Comparison: none -> kept
- Outcome: the price falls back over the next two days, more for a larger rise and a larger share -> adapted: a short graded by the mean of the standardised 24-hour rise and the standardised top-2 volume share, held 48 bars.
- Verdict transfer: yes: the same situation, sign and horizon are tested, and only the threshold on strength is made graded.
Forecast: The regime detector reads two measures. The first is `TopVolumesShareComponent` (period 24, top_k 2), the share of the last 24 hours' volume traded in its two heaviest hours. The second is `PriceEvolutionOnPeriodComponent` (24), the 24-hour return in percent. A bar is in the regime `mean_reversion` only when the share is at least 0.5 ("most" of the day's volume) and the return is above 0. On every other bar the book is flat. Inside the regime the forecast is the equal-weight mean of two parts: - the 24-hour rise, standardised (window 60, min_periods 20) and negated; - the top-2 volume share, standardised (window 60, min_periods 20, cap 40 so that shares above the threshold stay graded) and negated. The forecast is therefore always short or zero. Its size grows with the size of the rise and with how much of the day's volume the two busiest hours carry. The combined forecast is clipped at -20.
Config: 134-01_burst-rise-falls-back_1h_config.json
Criterion:
- Horizon: 48 bars
- Main measure: The mean unusual move of the cases over 48 bars, in the signal's (short) direction. A case is a short bet: a rise of the short forecast by at least 2 points, read once per 48-bar grid cell. The unusual move is the coin's 48-bar return from the signal bar's close, minus the coin's normal 48-bar drift (the mean over all its windows). Its t treats all cases of one day as one piece of evidence.
- Supporting check: The cases in the larger half of |forecast| at signal have a mean unusual move at or above that of the smaller half.
- Confirm: The mean unusual move is positive (price fell versus drift) with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is negative (price rose versus drift) with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with the supporting check failing. Fewer than 100 cases, or cases on fewer than 50 distinct days, is inconclusive whatever the t.
