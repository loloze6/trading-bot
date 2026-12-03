---
idea: 097-02_range-widening-precedes-decline
brief: 097_rising-calm-swing-widening-decline
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 87c5186eb602
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, the coin's 10-day average daily range (high minus low against the close) has widened -> kept: the header's regime plus `MeanBarRangeRatioComponent` "relative" over 10 days, graded by how far it widened.
- Comparison: against its 90-day average daily range -> kept: the same component's "expansion" form, the 10-day mean over the 90-day mean, minus 1.
- Outcome: the coin falls over the next 5 days, more as the widening grows -> kept: a short-only position, held 5 bars, sized by the widening.
- Verdict transfer: yes: the forecast is the idea's own measure inside its regime, so a confirm or a reject is the idea's.
Forecast: The forecast uses one component, `MeanBarRangeRatioComponent` (`long_period` 90, `short_period` 10, `range` "relative", `form` "expansion"). It reads the last 10 days' mean daily range as a share of the close, against the 90-day mean, minus 1. The value is standardised against its own past 90 values, so a usual size reads about 10. It is then negated and clipped at 0. The forecast is negative (short) only when recent ranges are wider than the 90-day average. The short grows linearly with the widening, up to a cap of -20. It is 0 when ranges are at or below their average. It never goes above 0, because the brief is short only. Step 3's code keeps the forecast at 0 outside the rising calm regime.
Config: 097-02_range-widening-precedes-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the bars on each window's non-overlapping 5-bar grid that are in the rising calm regime and have a forecast below 0. For each such bar, take the coin's 5-bar return minus the coin's normal 5-bar drift (its mean over all windows). Weight that excess return by the short's size (-forecast / 10) and sign it in the short's direction. The measure is the mean of these values. Its t is computed with cases of the same day summed together.
- Supporting check: The gradient must show. On the same cases, the short-direction excess return of the larger half of shorts (|forecast| above its median) minus that of the smaller half must be above 0.
- Confirm: The idea is confirmed when the weighted short-direction excess mean is above 0 with t ≥ 2, over at least 30 days of cases, and the supporting check is above 0.
- Reject: The idea is rejected when the weighted short-direction excess mean is below 0 with t ≤ -2, over at least 30 days of cases. This would mean widening ranges are followed by rises beyond the coin's drift.
- Inconclusive: Any t strictly between -2 and 2 is inconclusive. So is a confirming main measure whose supporting check is not above 0, and so is any result on fewer than 30 days of cases.
