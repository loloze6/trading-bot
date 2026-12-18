---
idea: 133-01_two-year-yield-rise-fall
brief: 133_two-year-yield-shifts-lead-coins
data-instruments: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the 2-year yield's rise over the past 20 days -> kept: `YieldChangeComponent` (2y, 20 bars) on the `us_2y_yield` feed.
- Comparison: against its usual 20-day change over the past year -> kept: `standardise` divides by the mean absolute 20-day change of the past 365 daily values.
- Outcome: the coin falls over the next 20 days (rises after unusual falls) -> kept: a signed short-when-up position held 20 bars, judged against holding the coin.
- Verdict transfer: yes: the forecast is exactly the idea's scaled yield change, sign-flipped, and the outcome is the coin's next 20-day move net of its drift.
Forecast: The forecast is the US 2-year yield's change over the last 20 daily bars, in percentage points. It is divided by the mean absolute value of that same change over the previous 365 bars, times 10 and capped at ±20, then negated. It is negative (short) when the yield rose, and larger in size the more unusual the rise. It is positive (long) when the yield fell unusually, and zero when the yield is unchanged. It is graded on every bar, with no regime, because the idea is a steady relation ("the more ... the more").
Config: 133-01_two-year-yield-rise-fall_1d_config.json
Criterion:
- Horizon: 20 bars
- Main measure: On each window's non-overlapping 20-bar grid, take the slope of the coin's next 20-bar return minus its mean 20-bar return over all windows (its drift) on the forecast at the grid bar (`post_pipeline_value`), pooled over the coins. The t is computed with the cases of one date summed together, because the signal is the same for every coin on a date.
- Supporting check: The mean drift-removed 20-bar return on grid cases with forecast ≥ +5 (unusual falls) minus that on cases with forecast ≤ −5 (unusual rises) is above 0.
- Confirm: The slope is positive with t ≥ 2 (dates as cases), and the supporting check's difference is above 0.
- Reject: The slope is negative with t ≤ −2 (dates as cases).
- Inconclusive: A t between −2 and 2, or a confirming slope whose check fails. The test needs at least 100 distinct grid dates with a nonzero forecast, and at least 30 cases on each side of ±5; with fewer, the result is inconclusive.
