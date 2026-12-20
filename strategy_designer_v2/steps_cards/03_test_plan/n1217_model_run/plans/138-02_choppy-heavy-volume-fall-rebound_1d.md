---
idea: 138-02_choppy-heavy-volume-fall-rebound
brief: 138_choppy-heavy-volume-fall-rebound
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6a88efaa337f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day in a choppy market -> adapted: "after a down day" made "while a down day", as a regime rule (the 1-day return below 0); choppy is the header's regime.
- Comparison: the day's volume against its 20-day average volume -> kept
- Outcome: the price rises over the next two days, more the heavier the volume -> kept
- Verdict transfer: yes: the config bets long only on choppy down days, sized by the volume ratio, and holds each bet for the idea's two days, so a confirm or a reject transfers.
Forecast: The regime detector selects only down days, where the 1-day close-to-close return is below 0. The header's choppy regime is added by code. Every other bar is flat. On a selected bar the forecast is the day's volume divided by the mean volume of the 20 prior days (`VolumeRatioComponent`, `period` 20, `exclude_current` 1), standardised over its past 60 values. The forecast is always positive, so the book is long only. It is about +10 when the down day trades its usual volume and grows continuously as the volume gets heavier, up to the cap of 20. It is zero on every bar that is not a choppy down day.
Config: 138-02_choppy-heavy-volume-fall-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The cases are the bars with a nonzero forecast (choppy down days), read once per cell of a non-overlapping 2-bar grid in each window. For each case, take the coin's 2-bar return from the signal bar's close minus the coin's mean 2-bar return over all its windows. Regress that excess return on the case's forecast (`post_pipeline_value`). The measure is the slope, with its t computed with the cases of one day taken together.
- Supporting check: The mean excess 2-bar return of the cases in the top third of the forecast minus that of the bottom third, Welch t, must be positive.
- Confirm: The slope is positive with t >= 2, and the top-minus-bottom-third difference is above 0.
- Reject: The slope is negative with t <= -2.
- Inconclusive: Any slope with |t| < 2 is inconclusive. A slope with t >= 2 but a top-minus-bottom difference at or below 0 is also inconclusive. So is any result with fewer than 100 cases on distinct days.
