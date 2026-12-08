---
idea: 114-05_jumpy-rise-gives-back
brief: 114_smooth-drift-continues-jumps-do-not
data-instruments: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin rose over 28 days, with its few largest up days carrying the gain -> kept: TopGainsShareOfRise (28 bars, k 3): zero without a 28-day gain, higher as the top days carry more of it.
- Comparison: the gain from the few largest up days against the whole 28-day gain -> kept: share = top-3 up-day gains / net rise, capped at 1 when the rest gave back.
- Outcome: over the next 14 days the coin gives back part of that gain, more the higher the share -> kept: a short sized by the share, held 14 bars, judged against the coin's normal drift.
- Verdict transfer: yes: the forecast is the idea's own share, short, graded, held for its 14-day horizon, so a confirm or reject is about the idea itself.
Forecast: TopGainsShareOfRiseComponent (period 28, k 3, form "share") outputs 0 when the 28-day net return is not positive. When it is positive, it outputs the share of that rise carried by the 3 largest up days, from near 0 for a smooth grind to 1 when those days carry all of it or more. The share is standardised over the 60 values before it, so its average size is about 10 and it is capped at 20. It is then negated. The forecast is 0 when there is no 28-day gain and negative otherwise, more short the more of the gain came from a few jumps. It is never positive.
Config: 114-05_jumpy-rise-gives-back_1d_config.json
Criterion:
- Horizon: 14 bars
- Main measure: The unusual move in the short direction, weighted by abs(forecast). It is read on bars at positions 0, 14, 28, ... of each window where the forecast is below 0. On each such bar, take -(close[t+14]/close[t] - 1 - the coin's normal 14-bar drift over all its windows). The t is Welch-free: the ordinary t of the weighted mean, with the cases of one day summed together.
- Supporting check: Among those cases, the mean unusual give-back of the third with the largest abs(forecast), minus that of the third with the smallest, must be above 0.
- Confirm: The weighted mean unusual give-back is above 0 with t >= 2, and the supporting check passes (top third minus bottom third above 0).
- Reject: The weighted mean unusual give-back is below 0 with t <= -2: coins with jumpy gains rose more than their drift afterwards.
- Inconclusive: Any t between -2 and 2. Also inconclusive: t >= 2 when the supporting check fails, or fewer than 150 independent cases (grid bars with a negative forecast, counted by distinct days).
