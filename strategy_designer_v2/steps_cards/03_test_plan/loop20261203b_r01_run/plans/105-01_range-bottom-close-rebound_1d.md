---
idea: 105-01_range-bottom-close-rebound
brief: 105_choppy-agitated-range-bottom-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: d47f1db0e1e9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy, agitated market; a daily close's place in its 20-day high-to-low range -> adapted: the regime comes from the header, and the depth below the range's middle is graded (a long-only brief drops the top half).
- Comparison: closes lower in the range against closes higher in it -> kept
- Outcome: a larger rise over the next 3 days the lower the close -> kept
- Verdict transfer: yes: the forecast grows as the close nears the 20-day range bottom inside the regime, and it is judged on the 3-day rise against the range position.
Forecast: The forecast uses DonchianBreakoutComponent with period 20, source "high_low" and form "position", the current bar included. Its raw value runs from -20 when the close is at the 20-day low to +20 at the 20-day high, and is 0 at the range's middle. It is standardised over 60 bars with min_periods 20, then negated, then clipped at 0. The forecast is therefore positive when the close is below the middle of the range. It grows steadily as the close nears the range bottom, up to the cap at 20. It is 0 in the upper half, since the brief is long only. The header's regime keeps the book flat outside choppy agitated bars.
Config: 105-01_range-bottom-close-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Use the in-regime bars where range_pos is recorded, on a non-overlapping 3-bar grid per window. The return is the coin's 3-bar forward return minus that coin's mean 3-bar return over all its windows. Regress it on the negated raw range position (-last_history_value of range_pos), with the standard error clustered by day.
- Supporting check: The mean excess 3-bar return of grid cases with forecast > 0 is above 0.
- Confirm: The slope's t is 2 or more and the supporting check's mean is above 0.
- Reject: The slope's t is -2 or less, meaning closes lower in the range are followed by smaller rises.
- Inconclusive: A slope t between -2 and 2, or a confirming slope whose supporting mean is not above 0. At least 100 grid cases are needed, with at least 30 of them having forecast > 0; fewer is inconclusive.
