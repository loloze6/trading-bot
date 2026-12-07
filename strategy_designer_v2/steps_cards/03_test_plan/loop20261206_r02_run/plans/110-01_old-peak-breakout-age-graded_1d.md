---
idea: 110-01_old-peak-breakout-age-graded
brief: 110_rising-calm-old-peak-clearance
data-instruments: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 4114b9b96084
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin closes above the highest close it had made before, in a rising calm market -> kept: a regime rule fires on a close above the prior 365-day closing high (the 52-week convention); the brief's regime is added by code.
- Comparison: the older the cleared peak, the larger the rise -> kept: inside the situation, the forecast grows with the bars since the cleared peak was set.
- Outcome: the coin keeps rising over the next 20 days -> kept: a long position held 20 daily bars, judged against holding the coin.
- Verdict transfer: yes: the test measures the clearing close, the peak's age and the 20-day rise as the idea states them, so its confirm or reject carries over to the idea.
Forecast: One indicator, ClearedPeakAgeComponent (period 365, age "since"). On a bar whose close is strictly above the highest of the prior 365 closes, it reads how many bars ago that peak was set (1 to 365). On every other bar it reads 0. The regime detector uses the same measure as a rule: a bar with a value of 1 or more goes to the `trending` slot. Every other bar goes to a null slot, so the book is flat there. The brief's rising-calm regime is added by code on top of this. Inside the slot, the forecast is that age standardised against its own past 365 values (min_periods 91). It is then clipped at 0, so the book is long only. The forecast is positive on clearing bars and larger the older the cleared peak, up to the +20 cap. It is never negative. Each clearing bar is a bet that the holding period keeps for 20 bars.
Config: 110-01_old-peak-breakout-age-graded_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The cases are the forecast's rises above 0 (clearing bars inside the regime), counted once per cell of the non-overlapping 20-bar grid of each window. For each case, take the coin's 20-bar return from the signal bar's close, minus the coin's mean 20-bar return over all its windows (the holding baseline). The measure is the mean of this excess, with its t; cases on the same day are summed into one piece of evidence.
- Supporting check: Split the cases at the median of the recorded raw peak age (`peak_age` last_history_value). The mean excess return of the older half minus that of the younger half must be above 0.
- Confirm: The main measure's mean excess is above 0 with t ≥ 2, and the older-half minus younger-half difference is above 0.
- Reject: The main measure's mean excess is below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2, and a positive main result whose age check fails. Fewer than 30 cases (or cases on fewer than 30 distinct days) across all coins and windows is inconclusive whatever the t.
