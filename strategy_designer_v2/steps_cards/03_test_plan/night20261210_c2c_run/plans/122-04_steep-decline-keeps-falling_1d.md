---
idea: 122-04_steep-decline-keeps-falling
brief: 122_falling-agitated-decline-spreads-over-week
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a coin's fall over its last 20 days, the larger the stronger -> kept
- Comparison: a larger recent decline against a smaller one -> kept
- Outcome: the coin falls further over the next 7 days -> kept
- Verdict transfer: yes: the forecast is the idea's own 20-day fall inside its regime, held 7 days and short only, so a graded relation between it and the next 7 days' move confirms or rejects the idea directly.
Forecast: One indicator: the coin's percent return over the last 20 daily bars (`PriceEvolutionOnPeriodComponent`, `comparison_period` 20). It is standardised against its own past 60 values, so a typical move reads about 10 in size. It is then clipped at a maximum of 0, so only falls give a position. The forecast is 0 when the coin is up over 20 days. It is negative, a short, when the coin is down, and it grows in size with the depth of the fall, up to -20. Step 3's code adds the regime, so the book holds nothing outside a falling, agitated market.
Config: 122-04_steep-decline-keeps-falling_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: The slope of the coin's 7-bar forward return, minus its normal 7-bar drift (holding the coin, all windows together), regressed on the recorded forecast. It uses regime bars on the non-overlapping 7-bar grid of each window, all coins pooled. A positive slope means that a more negative forecast, from a deeper fall, is followed by a lower excess return.
- Supporting check: Over the grid cases with a forecast below 0, the mean short-side excess return is above 0. That is -(r7 - drift), weighted by |forecast|.
- Confirm: The slope has t ≥ 2 and the supporting check's weighted mean is above 0.
- Reject: The slope has t ≤ -2, meaning deeper falls are followed by higher excess returns.
- Inconclusive: A slope t between -2 and 2, or a slope t ≥ 2 with the check not passing. Fewer than 30 independent grid cases with a forecast below 0 is inconclusive whatever the t.
