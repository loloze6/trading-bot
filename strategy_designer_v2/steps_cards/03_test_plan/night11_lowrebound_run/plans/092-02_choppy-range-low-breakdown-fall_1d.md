---
idea: 092-02_choppy-range-low-breakdown-fall
brief: 092_flat-month-low-breakdown-falls
data-instruments: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: a close near the coin's lowest close of the past 30 days, in a choppy market -> adapted: graded by closeness to the 30-day closing low; code adds the choppy profile.
- Comparison: closes nearer the low against closes farther from it -> kept: the position size grows with closeness, so nearer closes carry larger short positions.
- Outcome: a larger fall over the next 5 days -> kept: a short held for 5 bars.
- Verdict transfer: yes: short gains that grow with closeness to the low confirm the idea, and short losses that grow with closeness reject it.
Forecast: The forecast uses one indicator, DistanceFromHighComponent with period 30, source close, bar t included, extreme "low" and form "proximity" (power 1). It reads 1 / (1 + D), where D is the close's distance in percent above the lowest close of the past 30 days. The reading is 1 at the low and falls quickly toward 0 as the close rises away from it. It is standardised against its own past 60 values, then negated. The forecast is therefore always zero or below, and it is short only. It is near zero for closes far above the low and grows smoothly in size as the close nears the low, up to the -20 cap. It is never positive. The book is flat outside the choppy profile, which code adds.
Config: 092-02_choppy-range-low-breakdown-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the non-overlapping 5-bar grid of each window, taking bars with forecast below 0. For each case, the short gain is (-forecast / 10) x -(5-day return minus the coin's mean 5-day return over all windows). The measure is the mean of this gain over the cases, with its t (day-grouped) and the count of cases.
- Supporting check: Split the same cases into thirds by forecast size. The mean excess 5-day return of the largest third, minus that of the smallest third, must be below 0.
- Confirm: The mean short gain has t >= 2 over at least 100 cases, and the supporting check's difference is below 0.
- Reject: The mean short gain has t <= -2 over at least 100 cases.
- Inconclusive: Any t between -2 and 2, or a confirming t with a supporting difference of 0 or more. Fewer than 100 grid cases is also inconclusive.
