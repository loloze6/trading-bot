---
idea: 103-03_aged-agitation-decline-rise
brief: 103_falling-agitated-stretch-age-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: ea0cac3a7894
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, the count of days in a row the 90-day swing has stayed above its past year's median -> kept: the falling agitated regime is a condition, and the age is VolatilityMedianAgeComponent (90, 365), uncapped within a year, graded inside the regime.
- Comparison: the more days in a row, the larger the rise (longer stretches against shorter ones) -> kept: the position grows with the age, so the test compares gains across ages.
- Outcome: a rise over the next 5 days -> kept: long only, each bet held 5 bars.
- Verdict transfer: yes: the config measures the same age, in the same regime, over the same horizon and side, so a confirm or a reject carries over to the idea.
Forecast: Inside the falling agitated regime, the forecast is the swing-above-median age of VolatilityMedianAgeComponent. Its settings are `vol_period` 90, `lookback_period` 365 and `max_bars` 365, so the cap does not bind within a year. That age is standardised against its own past year of values: window 365, min_periods 91. It is then clipped at 0, so the forecast is long only. Inside the regime the age is always 20 or more, so the forecast is always positive there. It rises by one day's worth each bar the stretch lasts, so an older stretch gives a larger long. It is capped at 20. Outside the regime the book is flat; the regime is added by code.
Config: 103-03_aged-agitation-decline-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope of the coin's 5-bar return on the forecast. The return is taken minus the coin's mean 5-bar return over all its windows, so the market's own drift is removed. Cases are regime bars with a forecast above 0, on the non-overlapping 5-bar grid of each window, all coins pooled. The slope's t is computed with cases on the same day summed together.
- Supporting check: The book's Sharpe on the days of its regime, minus holding's Sharpe on the same coin-days, is above 0. Both are measured before costs.
- Confirm: The slope is positive with t ≥ 2, and the supporting check passes.
- Reject: The slope is negative with t ≤ -2: older agitated stretches are followed by smaller excess rises than younger ones.
- Inconclusive: Any slope with t between -2 and 2, and a confirming slope whose supporting check fails. Also any result from fewer than 30 non-overlapping cases, or from cases falling in fewer than 10 separate falling agitated periods.
