---
idea: 102-01_lower-shadow-length-rebound
brief: 102_choppy-agitated-lower-wick-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: d47f1db0e1e9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy agitated market, a day with a long lower shadow -> adapted: the regime comes from the header; "long" becomes a regime rule (shadow at least half the 20-day mean range), and the forecast is graded inside it.
- Comparison: the shadow measured against the coin's average daily range over the past 20 days -> kept: `LowerWickComponent` with `mean_range` and `base_period` 20.
- Outcome: a rise over the next 3 days, larger for longer shadows -> kept: a 3-bar horizon, long only, with the position growing with the shadow.
- Verdict transfer: yes: the test holds long only on regime days with a long shadow, sized by the shadow, for 3 days, so its result is the idea's.
Forecast: The forecast reads the day's lower shadow, (min(open, close) − low), divided by the mean of (high − low) over the last 20 days, today included. The regime detector puts a day in the active slot only when this shadow is at least 0.5 mean ranges; on every other day the book is flat. The 0.5 level is my choice, since neither the idea nor the brief gives a number. Inside the active slot, the shadow is standardised against its own past 60 values with target 5. A shadow of about 2 usual shadows (the regime's floor) gives roughly +10, and the cap of +20 is reached near 4 usual shadows. Target 5 is used so the active days do not all sit at the cap. The forecast is clipped at 0, so it is long only. Step 3's code adds the choppy-agitated vetoes, so nothing is held outside that regime.
Config: 102-01_lower-shadow-length-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: For each case (a long bet: the forecast rises by at least 2 points, one per cell of a non-overlapping 3-bar grid in each window), take the coin's 3-day return from the signal close minus the coin's mean 3-day return over all windows. Report the mean and its t, with same-day cases summed.
- Supporting check: Across the cases, the excess 3-day return regressed on the forecast at the signal bar has a positive slope (a longer shadow gives a larger rise).
- Confirm: The mean excess 3-day return is above 0 with t ≥ 2, and the supporting slope is positive.
- Reject: The mean excess 3-day return is below 0 with t ≤ −2.
- Inconclusive: Any t between −2 and 2, or a t ≥ 2 with a slope that is not positive. Fewer than 30 cases (or fewer than 30 distinct days) is inconclusive whatever the t.
