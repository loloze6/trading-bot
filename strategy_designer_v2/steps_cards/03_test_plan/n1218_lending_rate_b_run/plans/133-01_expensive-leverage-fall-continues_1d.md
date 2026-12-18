---
idea: 133-01_expensive-leverage-fall-continues
brief: 133_leverage-cost-decides-fall-continuation
data-instruments: BCH, ATOM, ZEC, LDO, FIL, DOGE, GRT, CRV, TRX, ETH, XMR, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the 30-day Bitfinex dollar lending rate stands high and the coin has fallen over the last 3 days -> adapted: both are regime conditions (the rate above its 90-day mean, the 3-day return below 0), and inside them the forecast is graded by the rate's excess and the fall's depth, added rather than multiplied.
- Comparison: the rate against its own past 90 days -> kept: today's rate over the mean of its prior 90 daily values, with "high" taken as above that mean by convention.
- Outcome: the coin keeps falling over the next 5 days, more so the higher the rate and the deeper the fall -> kept: short, held 5 daily bars, judged against the coin's normal 5-day drift.
- Verdict transfer: yes: the book is short only while both conditions hold and grows with both strengths, so a 5-day continuation or its absence shows directly in what follows its positions.
Forecast: Two regime conditions decide when the book can be short. The first is a veto that sends the bar to a flat slot unless the lending rate (`LendingRateLevelComponent`, period 1) stands above the mean of its prior 90 daily values. This uses standardise with window 90, so 10 equals the mean, and anything at or below 10 is flat. The second is a rule that selects the active slot only when the 3-day return (`PriceEvolutionOnPeriodComponent`, 3) is below 0. Every other bar is flat. Inside the regime the forecast is the equal-weight mean of two parts: - minus the standardised rate, about -10 to -20, which grows as the rate rises further above its 90-day mean; - the standardised 3-day return (window 60), which is negative inside the regime and grows with the depth of the fall. The forecast is therefore always zero or negative. It is about -5 at the regime's edges and reaches -20 for a rate at twice its mean together with a deep fall. It is never positive.
Config: 133-01_expensive-leverage-fall-continues_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The unusual move in the short direction per case. A case is a short bet (a fall of the forecast of at least 2 points), read once per 5-bar grid cell of each window. The unusual move is minus (the coin's 5-day return from the signal bar's close, minus the coin's mean 5-day return over all its windows on non-overlapping stretches). Report its mean and a t-statistic with same-day cases summed.
- Supporting check: Split the cases at the median absolute forecast. The mean unusual move of the larger half must exceed that of the smaller half.
- Confirm: The mean unusual move is positive with t ≥ 2 (the coin falls more than its normal drift after the signal), and the supporting check passes.
- Reject: The mean unusual move is negative with t ≤ -2 (the coin rises more than its normal drift after the signal).
- Inconclusive: Any t between -2 and 2. Also a positive main measure with a failed supporting check. Also fewer than 50 cases, or cases falling on fewer than 30 distinct days, over all coins and windows.
