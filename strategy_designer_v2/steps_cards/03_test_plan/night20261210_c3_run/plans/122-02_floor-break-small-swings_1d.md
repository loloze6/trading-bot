---
idea: 122-02_floor-break-small-swings
brief: 122_calm-uptrend-floor-break-slides
data-instruments: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, a daily close below the lowest low of the previous 20 days -> kept: a regime rule on the close against the lowest low of bars t-20..t-1, with rising calm added by code.
- Comparison: the fall is larger the smaller the daily swings over the 20 days before the break -> adapted: graded by the mean relative daily range of the last 20 bars against its 360-day mean (the break bar is included).
- Outcome: the coin falls over the next 5 days -> kept: a short position held 5 bars.
- Verdict transfer: yes: the test shorts exactly the breaks inside rising calm and sizes each short by how quiet the prior 20 days were, so a confirm or a reject carries over to the idea.
Forecast: The regime detector selects the bars where the close is below the lowest low of the prior 20 bars, which is when `DistanceFromHighComponent` (period 20, source "high", extreme "low", exclude_current 1) is below 0. Code adds the rising calm vetoes, and every other bar is flat. On selected bars the forecast is short only. It is minus the standardised `MeanBarRangeRatioComponent` (long 360, short 20, relative ranges, form "ratio"). That component is the 360-day mean daily range divided by the 20-day mean daily range, so it grows as the recent daily swings shrink. It is standardised over its own last 360 values, so it averages about -10. The short is larger the quieter the 20 days into the break were and smaller the busier they were. The forecast is never positive.
Config: 122-02_floor-break-small-swings_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: For each coin, take a non-overlapping 5-bar grid in each window, using only bars in rising calm (the record's regime columns). Compare the 5-day return from break cases (a short bet made on the grid cell) with the 5-day return on the other rising calm grid bars, using Welch's t on cases minus other bars, before costs.
- Supporting check: Across the break cases, regress the 5-day return on the size of the short position (|post_pipeline_value|). The slope must be below 0, so that quieter pre-break swings come with larger falls.
- Confirm: The main difference has a Welch t of -2 or less (breaks fall more than other rising calm days) and the supporting slope is below 0.
- Reject: The main difference has a Welch t of +2 or more: after breaks the coin rises more than on other rising calm days.
- Inconclusive: The main measure has a t between -2 and +2, or a t of -2 or less with a slope at or above 0. Fewer than 30 break cases across all coins and windows is also inconclusive, whatever the t.
