---
idea: 066-01_choppy-calm-low-close-continues
brief: 066_choppy-calm-low-close-continues
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84986dbe897f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy calm market, with the coin closing low within its day's range -> adapted: the regime is the condition, and inside it the close's location toward the day's low sets the graded size.
- Comparison: lower closes against higher closes within the day's range -> kept
- Outcome: a larger fall over the next day -> kept
- Verdict transfer: yes: the forecast is exactly the close's location toward the low, held short for one day inside the regime.
Forecast: The forecast uses one indicator, CloseLocationInRangeComponent with reference "high", computed on each daily bar. It reads (high − close) / (high − low): 0 when the close is at the day's high and 1 when it is at the day's low. Standardise (window 60, min_periods 20) puts it on the scale of its own past values, so an average reading gives about 10, capped at 20. Negate then makes it a short. So the forecast is zero or negative, never long. It is near 0 for a close at the high and grows more negative the nearer the close sits to the low. Step 3's code adds the regime, so the book is flat outside choppy calm bars.
Config: 066-01_choppy-calm-low-close-continues_1d_config.json
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: On every bar of the regime with a non-zero forecast, compute the per-bar gain g = (forecast / 10) × (close[t+1] / close[t] − 1 − the coin's mean daily return over all windows). This is the forecast-weighted excess next-day move, so it is positive when the short is right. Take its mean and its t, with the cases of one day summed together.
- Supporting check: Split the regime bars into thirds by forecast. Welch t of the de-drifted next-day return of the most negative third (closes nearest the low) minus that of the least negative third (closes nearest the high). The check passes when this difference is below 0.
- Confirm: The mean of g is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean of g is below 0 with t ≤ −2. That would mean lower closes are followed by relative rises.
- Inconclusive: Any t between −2 and 2, or t ≥ 2 with the supporting check failing. The test needs at least 300 regime bars falling on at least 100 distinct days; with fewer, the result is inconclusive whatever the t.
