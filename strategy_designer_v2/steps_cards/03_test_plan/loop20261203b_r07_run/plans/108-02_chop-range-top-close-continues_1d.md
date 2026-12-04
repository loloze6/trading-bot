---
idea: 108-02_chop-range-top-close-continues
brief: 108_choppy-agitated-strength-carries
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 85ae75332ca5
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy agitated market, a coin closing near the top of its 30-day high-low range -> adapted: the regime is added by code, and "near the top" is a detector rule on the close's place in the 30-day high-low range, taken as the top fifth by the Williams %R convention (graded inside).
- Comparison: the closer the close is to the 30-day high, the larger the rise -> kept: the forecast grows with the close's nearness to the 30-day high.
- Outcome: keeps rising over the next 5 days -> kept: long, held 5 daily bars.
- Verdict transfer: yes: the test measures near-top closes, graded by nearness to the high, against the next 5 days' rise inside the named regime.
Forecast: The forecast is active only in the choppy agitated regime, and only on bars whose close sits in the top fifth of its 30-day high-low range. That means a range position (2 x pos − 1) of at least 0.6, a regime rule on `DonchianBreakoutComponent` (period 30, high_low, sf 1). The book is flat on every other bar. Inside, the forecast is the close's proximity to the 30-day high, 1 / (1 + percent distance below max(high, 30 bars)) from `DistanceFromHighComponent`, standardised over its past 60 values. It is always positive (long only). It is about 20 at the high and smaller the further the close sits below it.
Config: 108-02_chop-range-top-close-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are the 5-bar grid bars where the forecast is above 0. For each case, take the coin's return over the next 5 bars minus the coin's mean 5-bar return over all its windows (the holding baseline). Measure the t of the mean of these excess returns, with cases grouped per day.
- Supporting check: Across the cases, the Pearson correlation between the forecast and the 5-bar excess return is above 0 (closer to the high, larger rise).
- Confirm: The mean excess return is positive with t ≥ 2, and the forecast–excess correlation is above 0.
- Reject: The mean excess return is negative with t ≤ -2: near-top coins do worse than holding over the next 5 days.
- Inconclusive: Any t between -2 and 2 is inconclusive, as is a confirming t with a correlation at or below 0. Fewer than 30 non-overlapping cases on at least 20 distinct days is also inconclusive.
