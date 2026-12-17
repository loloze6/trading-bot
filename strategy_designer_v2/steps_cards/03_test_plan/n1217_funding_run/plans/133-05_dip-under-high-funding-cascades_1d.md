---
idea: 133-05_dip-under-high-funding-cascades
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin fell over the last day while its funding sits above its own 90-day average -> kept: both are a regime (a one-day fall veto, funding minus its 90-day mean above 0), flat outside it.
- Comparison: the funding gap, today's funding against its own 90-day average -> kept: the forecast grows with the latest funding minus its 90-day mean, each on its own scale.
- Outcome: the coin falls further over the next 3 days, more so the larger the gap -> kept: a short held 3 bars, sized by the gap.
- Verdict transfer: yes: the book is short only in the stated situation, sized by the stated gap, for the stated 3 days, so its excess fall confirms or rejects the idea itself.
Forecast: The forecast is computed only on bars where the coin's 1-day return is below 0 and the day's funding print is above its 90-day mean. A regime score equal to that gap in basis points must be above 0. Every other bar is flat. Inside the regime the forecast is the mean of four components: - funding now: `FundingRateComponent` with period 1, which is minus funding in bps; - funding's 90-day mean: the same component with period 90, at weight -1; - two standardised constants of +10 and -10, which cancel exactly. Each funding component is standardised over 90 bars with min_periods 22. The forecast is therefore half of (standardised current minus standardised 90-day mean). This is about -5 times the funding gap in units of funding's usual size. The forecast is negative (short) when funding is above its average. It is near 0 when the gap is small and grows with the gap, capped at 20 per component. It is never set long by design.
Config: 133-05_dip-under-high-funding-cascades_1d_config.json
Criterion:
- Horizon: 3 bars
- Main measure: For each case (a short bet of the forecast, read once per 3-bar grid cell), take the coin's 3-day return from the signal's close minus the coin's normal 3-day drift over all windows, signed in the short direction. Report its mean and its t, with cases on the same day summed into one piece of evidence.
- Supporting check: The mean signed excess return of the cases whose |forecast| is above the median exceeds that of the cases below the median.
- Confirm: The main measure's t is 2 or more and the supporting check passes.
- Reject: The main measure's t is -2 or less: the coin rises more than its drift after these setups.
- Inconclusive: A t between -2 and 2, or a t of 2 or more with a failed check. Fewer than 50 cases, or cases falling on fewer than 30 distinct days, is also inconclusive.
