---
idea: 133-03_unpriced-yield-rise-catchup-fall
brief: 133_two-year-yield-shifts-lead-coins
data-instruments: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the 2-year yield rose unusually over 20 days and the coin's 20-day return has not fallen -> adapted: both are regime vetoes. "Unusually" means a 20-day rise of at least twice the past year's mean absolute 20-day change; "not fallen" means a 20-day return of 0 or more. Inside the regime the position is graded.
- Comparison: the yield's rise against its usual change -> kept: the 20-day change is divided by its mean absolute value over the past 365 bars.
- Outcome: the coin falls over the next 20 days, more with a larger yield rise and less given back -> kept: a short held 20 bars, graded by the yield rise and the coin's 20-day return.
- Verdict transfer: yes: the test acts only in the idea's situation, sizes the short by its two strengths, and judges the coin's 20-day move against its usual drift.
Forecast: The forecast exists only while two conditions hold. First, the 2-year yield's 20-day change, divided by its mean absolute value over the prior 365 bars and multiplied by 10, is at least 20, which is twice the usual change. Second, the coin's 20-day percent return is at least 0. On every other bar the book is flat. Inside that situation the forecast is short. It is the mean of two values, each standardised over the 60 bars before it (60 and 20) and then negated: the 2-year yield's 20-day change, and the coin's 20-day return. Both are positive inside the situation, so the forecast is negative. It is larger in size the larger the yield rise against its recent size and the more the coin has held up, that is, the less it has given back. It is capped at -20.
Config: 133-03_unpriced-yield-rise-catchup-fall_1d_config.json
Criterion:
- Horizon: 20 bars
- Main measure: A case is a short bet: a fall of the forecast of at least 2 points, read once per 20-bar grid cell of each window. For each case, take minus the coin's 20-bar return from the signal bar's close, minus minus the coin's mean 20-bar return over all its windows. This is the unusual move in the short direction. Report its mean and its t, with cases on the same day summed.
- Supporting check: none
- Confirm: The mean unusual move of the cases is above 0 with t ≥ 2.
- Reject: The mean unusual move of the cases is below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a result on fewer than 30 cases or fewer than 10 distinct case days, because the yield signal is the same for every coin and cases cluster by date.
