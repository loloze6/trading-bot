---
idea: 133-04_unpriced-yield-fall-catchup-rise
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
- Situation: the 2-year yield's 20-day change was an unusual fall, and the coin's own 20-day return has not risen -> adapted: both are regime vetoes, and the position is graded inside them. "Unusual" takes the guide's tail convention: the 20-day change at or below the 10th percentile of its own history.
- Comparison: the yield fall is judged against its usual change -> kept: the percentile rank of the 20-day change within its own past values.
- Outcome: the coin rises over the next 20 days, more with a larger yield fall and a smaller prior gain -> kept: 20 bars long-side, sized by the yield fall and by the coin's prior shortfall.
- Verdict transfer: yes: the book is long only in the stated situation, sized as the idea says, and is judged on the 20-day move that follows.
Forecast: The book holds a position only on bars that meet two conditions. First, the US 2-year yield's 20-day change ranks in the lowest 10 % of its own history. Second, the coin's 20-day return is 0 or below. On every other bar the forecast is 0. Inside that regime the forecast is the equal-weight mean of two standardised parts (window 60, min_periods 20). The first part is the 20-day 2-year yield change, negated, so it is positive and grows with the size of the fall. The second part is the coin's 20-day return, negated, so it is 0 when the coin is flat and grows the more the coin has fallen. Each part is clipped at 0, so the forecast is never negative. A deeper yield fall and a weaker coin both give a larger long position.
Config: 133-04_unpriced-yield-fall-catchup-rise_1d_config.json
Criterion:
- Horizon: 20 bars
- Main measure: Cases are bars with forecast > 0 on each window's non-overlapping 20-bar grid. For each case, take the coin's 20-bar forward return minus the coin's mean 20-bar return over all its windows. Average these excess returns, with a t computed with cases of the same day summed into one piece of evidence, since the yield signal is the same for every coin.
- Supporting check: Across the cases, the least-squares slope of excess return on forecast is not negative with a day-clustered t ≤ -2.
- Confirm: The mean excess return is > 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean excess return is < 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive, as is a confirm-level main measure whose check fails. The test also needs at least 30 cases spread over at least 15 distinct grid days; fewer than that is inconclusive.
