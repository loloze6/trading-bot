---
idea: 108-03_chop-gain-at-high-continues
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
- Situation: a coin that gained over the past 20 days and closes near its 30-day high, in a choppy, agitated market -> adapted: the 20-day gain times the close's convex nearness to its 30-day closing high; the forecast is zero without a gain and graded by nearness rather than cut at a level; the regime is added by code.
- Comparison: larger gain and nearer high against weaker coins, and against holding -> kept: the forecast grows with gain times nearness, and is judged against the coin's normal 5-day drift.
- Outcome: the price keeps rising over the next 5 days, more for stronger cases -> kept: the 5-bar forward return after the coin's drift, long only.
- Verdict transfer: yes: confirmation means strong, near-high coins out-earn the drift in the regime, and a reject means they give the strength back.
Forecast: One component, HighProximityMomentumComponent, with period 30, return_period 20, convex proximity and power 2. It equals the 20-day percent return times (1/(1+D))², where D is the close's percent distance below its 30-day closing high. It is standardised over 60 bars with min_periods 20, then clipped at 0 so the book is long only. The forecast is positive only when the coin rose over 20 days. Its size grows with the gain and falls off steeply as the close sits further below the 30-day high. It is zero on any coin that fell. Code adds the choppy-agitated regime, so the book holds nothing outside it.
Config: 108-03_chop-gain-at-high-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The coin's 5-bar forward return minus its normal 5-bar drift (mean over all windows), on cases. A case is a bar with forecast > 0 inside the regime, read on the non-overlapping 5-bar grid of each window. The test is the t of the mean, with cases on the same day taken together.
- Supporting check: The Spearman correlation between the forecast and that excess return over the same cases is above 0.
- Confirm: The mean excess return is positive with t ≥ 2, the correlation is above 0, and there are at least 30 cases.
- Reject: The mean excess return is negative with t ≤ -2 over at least 30 cases, meaning the strength is given back.
- Inconclusive: Any t between -2 and 2, a confirm-strength mean with a correlation at or below 0, or fewer than 30 non-overlapping cases.
