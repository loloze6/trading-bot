---
idea: 094-01_light-volume-day-week-fall
brief: 094_light-volume-days-precede-decline
data-instruments: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6273076d1c09
---
Fidelity:
- Situation: a day's volume lighter than usual, the lighter the stronger -> kept
- Comparison: the coin's average daily volume over the past 30 days -> kept
- Outcome: price falls over the next 7 days, more the lighter the day -> kept
- Verdict transfer: yes: the forecast is the day's lightness against its prior 30-day mean, short only, judged on the next 7 days' fall.
Forecast: The forecast is built from the day's volume divided by the mean volume of the 30 days before it (`VolumeRatioComponent`, period 30, exclude_current 1), in log form. It is standardised over its past 60 values, then clipped at a maximum of 0. It is negative (short) only on days lighter than the prior 30-day average. Its size grows with the log shortfall, so a day half as heavy as usual gives about twice the short of a day 30% light. It is exactly 0 on days at or above the average. It is never positive.
Config: 094-01_light-volume-day-week-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 7 bars
- Main measure: The cases are the cells of a non-overlapping 7-bar grid in each window where the forecast is below 0. On these cases, regress the coin's 7-bar forward return minus its mean 7-bar return over all windows (excess over holding) on the forecast. The slope is pooled over coins, before costs, and its t takes cases from the same day together.
- Supporting check: The mean 7-bar excess return over the same cases is negative, with t ≤ -2 (cases from the same day taken together).
- Confirm: The slope is positive with t ≥ 2 (deeper shorts are followed by larger excess falls), and the supporting check passes.
- Reject: Either the slope is negative with t ≤ -2, or the mean excess return of the cases is positive with t ≥ 2.
- Inconclusive: Any other result is inconclusive, including slopes or means with |t| < 2 and a significant slope without a significant fall. At least 100 grid cases on at least 60 distinct days are needed; with fewer, the result is inconclusive.
