---
idea: 087-02_swing-scaled-month-high-gap
brief: 087_falling-agitated-near-month-high-fades
data-instruments: BCH, AVAX, XMR, INJ, GRT, DOGE, FIL, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a coin's close is near its highest close of the past 30 days, with the gap counted in 30-day daily swings -> kept: the gap (close − 30-day highest close) / that high / the 30-day std of daily returns; step 3's code adds the regime.
- Comparison: a smaller gap against a larger one -> kept: the short grows linearly as the swing-scaled gap shrinks.
- Outcome: a larger fall over the next 3 days -> kept: a short position held 3 bars, sized by nearness.
- Verdict transfer: yes: the forecast is the idea's own swing-scaled gap, short only, inside its regime and over its 3-day horizon.
Forecast: The indicator is `VolatilityScaledDistanceFromHighComponent` with period 30, vol_period 30, source close, bar t included, base level and scale usual_moves. It gives d, the close's distance below its 30-day highest close, in 30-day daily swings. d is 0 at the high and negative below it. It is standardised over 60/20, giving d_s between −20 and 0, about −10 on average. It is combined at weight −1 with a constant at −10 at weight 2 (`BuyAndHoldStrategy`, standardised and negated). The total weight is 1, so the forecast is −20 − d_s. The forecast is −20 (fullest short) with the close at the month's closing high. It is about −10 at the usual gap, and it rises linearly to 0 as the gap reaches twice its usual size or more. It is never positive, so the book is short only. The regime vetoes added by code keep it flat outside falling agitated.
Config: 087-02_swing-scaled-month-high-gap_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The cases are bars in the regime with forecast < 0, sampled on each window's non-overlapping 3-bar grid. For each case, take the coin's 3-day return minus its mean 3-day return over all windows. Compute Welch's t of that excess return in the most-negative-forecast tercile (nearest the high) minus the least-negative tercile (farthest from it).
- Supporting check: The mean per-case gain before costs, (forecast / 10) × the excess 3-day return, is above 0. This is the short earning against holding the coin.
- Confirm: The idea is confirmed only when both hold: - the main difference has t ≤ −2 (the nearest tercile falls more); - the mean gain is above 0.
- Reject: The main difference has t ≥ +2. That means closes near the high are followed by smaller falls or larger rises than closes far from it.
- Inconclusive: The idea is inconclusive in any of these cases: - the main t is between −2 and +2; - the main t is ≤ −2 but the mean gain is ≤ 0; - there are fewer than 30 grid cases in either tercile (90 in all).
