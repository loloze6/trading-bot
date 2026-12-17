---
idea: 133-06_rise-under-low-funding-squeezes
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 722ac2442569
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin rose over the last day while its funding sits below its own 90-day average -> kept: both are regime rules (1-day return > 0, funding gap > 0), and the book is flat outside them.
- Comparison: funding against its own 90-day average; larger gap, stronger effect -> kept: the gap is the prior 90-day mean minus today's rate, and the forecast is graded by it inside the regime.
- Outcome: the coin rises further over the next 3 days -> kept: long, held 3 daily bars, judged against the coin's normal 3-day drift.
- Verdict transfer: yes: the config builds the idea's own situation, gap and horizon, so a confirm or a reject here is one for the idea.
Forecast: The regime detector reads two raw values at each daily close. - The 1-day return: `PriceEvolutionOnPeriodComponent` with comparison_period 1. - The funding gap: `FundingRateComponent` with base "prior_mean", period 1 and base_period 90. It is the prior 90-day mean of the funding rate minus today's rate, in basis points, so it is positive when funding sits below its average. The bar is in the active regime only when both values are above 0. Every other bar is flat (forecast 0). Inside the regime, the forecast is the same funding gap, standardised against its own last 91 values (min_periods 23). That puts it on a scale where a typical gap gives about +10, capped at +20. A clip at 0 keeps it long only. The forecast is positive and grows linearly with the size of the funding gap. It is 0 whenever the day did not rise or funding is at or above its 90-day average.
Config: 133-06_rise-under-low-funding-squeezes_1d_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The unusual move of the cases. A case is a long bet (a rise of the forecast of at least 2 points), read once per 3-bar grid cell. The unusual move is the case's 3-bar return from the signal close, minus the coin's normal 3-bar drift (its mean non-overlapping 3-bar return over all windows). Take the mean over cases, with its t computed by day, before costs.
- Supporting check: Split the cases at the median forecast size. The mean unusual move of the upper half must exceed that of the lower half (the difference must be above 0).
- Confirm: The idea is confirmed when both hold: the mean unusual move is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The idea is rejected when the mean unusual move is below 0 with t ≤ -2.
- Inconclusive: These results neither confirm nor reject: - a t between -2 and 2; - t ≥ 2 while the supporting check fails; - fewer than 100 cases, or cases falling on fewer than 50 distinct days.
