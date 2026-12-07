---
idea: 107-02_climax-volume-quick-normalisation
brief: 107_falling-agitated-climax-volume-fade
data-instruments: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 863cfcbfa2db
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a recent day with volume far above its 20-day average, and price since then staying above that day's low. -> adapted: the falling agitated regime is added by code; "far above" takes the convention of 2x the prior 20-day mean, for a climax 1 to 4 days back; the low is held on closes since the climax; "after X" becomes "while X".
- Comparison: the fewer days volume took to fall back to its 20-day average, the larger the rise. -> adapted: measured as the speed of the fall, the drop in log volume ratio per day from the climax to the first normal day, so the position is graded instead of taking a few fixed day-count levels.
- Outcome: the coin rises over the next 5 days. -> kept: long only, held 5 daily bars.
- Verdict transfer: yes: the bets are the idea's situation, sized by how fast volume normalised, and judged on their 5-day move above the coin's normal drift.
Forecast: The forecast uses one component, ClimaxVolumeNormalisationSpeedComponent, with window 4, base_period 20, multiple 2.0, form "log_slope" and hold 1. - It is non-zero only when, in the last 4 days, a day traded at least 2x its prior 20-day mean volume, and no close since has fallen under that day's low, and volume has since returned to its own 20-day mean. - Its value is then (ln of the climax volume ratio minus ln of the normal-day ratio) divided by the days taken. It is larger the faster volume fell back. - On every other bar it is 0, so the book holds nothing outside the situation. The code also keeps the book flat outside the falling agitated regime. - The value is standardised (window 60, min_periods 20) and clipped at 0, so the forecast is never short. - A signed_power step (exponent 3, pivot 20) damps slow fades towards 0 and keeps the fastest ones large. This is the strongest graded dead zone allowed, used because a climax is a rare extreme.
Config: 107-02_climax-volume-quick-normalisation_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: - A case is a bet: a rise of the forecast of at least 2 points, read once per 5-bar grid cell of each window. - For each case, measure the coin's 5-bar return from the signal's close minus the coin's normal 5-bar drift over all windows (the unusual move). - Take the mean of the unusual move over the cases, with its t computed with the cases of one day taken together.
- Supporting check: Split the cases at the median forecast. The mean unusual move of the upper half minus that of the lower half must be above 0.
- Confirm: The mean unusual move is above 0 with t ≥ 2, and the upper-half-minus-lower-half difference is above 0.
- Reject: The mean unusual move is below 0 with t ≤ -2.
- Inconclusive: Any result with t between -2 and 2, or a positive mean whose upper-half-minus-lower-half difference is 0 or below. A verdict needs at least 30 cases on at least 20 distinct days; with fewer it is inconclusive.
