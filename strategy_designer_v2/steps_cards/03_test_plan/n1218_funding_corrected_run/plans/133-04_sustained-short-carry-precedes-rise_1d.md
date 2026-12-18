---
idea: 133-04_sustained-short-carry-precedes-rise
brief: 133_crowded-funding-positioning-unwinds
data-instruments: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's 7-day funding total sits below its usual 7-day total over the past 90 days -> kept
- Comparison: the 7-day total against the usual 7-day total over 90 days -> kept: the 7-day mean funding minus the 90-day mean funding, each standardised over 90 days.
- Outcome: the price rises more over the next 5 days, the further below -> kept: the forecast grows with the shortfall and is held 5 daily bars.
- Verdict transfer: yes: the forecast is the funding shortfall itself, so a 5-day return that rises with it confirms the idea and one that falls with it rejects it.
Forecast: The forecast compares two readings of the coin's funding. `FundingRateComponent` with period 7 gives minus the mean daily funding of the last 7 days (in bp). The same component with period 90 gives minus the 90-day mean, which is the usual level. Each is standardised over 90 bars (min_periods 22). The 7-day reading gets weight +1 and the 90-day reading gets weight -1, so the forecast is their difference. Two constant offsets of +10 and -10 cancel out; they exist only to keep the total weight above zero. The result is (fast − slow) / 2. It is positive and grows when the last week's funding is below its 90-day usual level (shorts crowded). It is zero when the two are equal. It is negative when recent funding is above usual. It is continuous throughout, with no dead zone, because the idea states a steady graded relation.
Config: 133-04_sustained-short-carry-precedes-rise_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The slope of each case's 5-day forward return on the forecast at its bar. The return is the coin's close[t+5]/close[t] − 1 minus that coin's mean 5-day return over all its windows. Cases are taken on the non-overlapping 5-bar grid of each window, pooled over coins. The t of the slope groups cases of the same day together.
- Supporting check: On grid cases with forecast ≥ +5, the mean 5-day return minus the coin's mean 5-day return is above 0.
- Confirm: The slope's t is ≥ +2 and the supporting check passes.
- Reject: The slope's t is ≤ −2.
- Inconclusive: A t between −2 and +2, or t ≥ +2 with the supporting check failing. At least 300 grid cases with a recorded forecast are needed, and at least 50 of them with forecast ≥ +5; with fewer, the result is inconclusive.
