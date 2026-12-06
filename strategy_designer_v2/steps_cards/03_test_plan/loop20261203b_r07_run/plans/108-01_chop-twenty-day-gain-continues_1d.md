---
idea: 108-01_chop-twenty-day-gain-continues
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
- Situation: a coin with a 20-day gain, in a choppy, agitated market -> adapted: the regime is added by code; inside it the 20-day gain is graded, and the forecast is zero when the gain is zero or negative (long only).
- Comparison: a larger 20-day gain against a smaller one -> kept: the position grows with the gain.
- Outcome: keeps rising over the next 5 days, more when the gain is larger -> kept: held for 5 bars, judged on 5-bar returns against the forecast's size.
- Verdict transfer: yes: the test measures the same gain, in the same regime, over the same horizon, and asks the same question about size.
Forecast: The forecast is the coin's 20-bar percent return (PriceEvolutionComponent, period 20). It is standardised against the mean absolute size of its own previous 60 values (min_periods 20), so a usual gain gives about +10, and it is capped at 20. It is then clipped at 0 from below, because the brief is long only. It is positive and grows linearly with the 20-day gain. It is zero when the 20-day return is zero or negative. Outside the choppy agitated regime, which step 3's code adds, it is zero.
Config: 108-01_chop-twenty-day-gain-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the in-regime bars on the non-overlapping 5-bar grid of each window. On it, regress each coin's 5-bar forward return minus that coin's mean 5-bar return over all windows (its drift, as holding it) on the bar's forecast. The measure is the t of that slope, with cases of the same day pooled.
- Supporting check: The mean drift-removed 5-bar return over grid cases with forecast > 0 is above 0.
- Confirm: The slope's t is 2 or more and the supporting mean is above 0, with at least 30 grid cases with forecast > 0.
- Reject: The slope's t is -2 or less (larger gains are followed by smaller or negative excess returns), with at least 30 cases with forecast > 0.
- Inconclusive: Any slope t between -2 and 2 is inconclusive. A t of 2 or more with a supporting mean of 0 or less is also inconclusive. So is any result with fewer than 30 grid cases with forecast > 0 inside the regime.
