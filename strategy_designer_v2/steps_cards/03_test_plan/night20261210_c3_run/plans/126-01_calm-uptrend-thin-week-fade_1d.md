---
idea: 126-01_calm-uptrend-thin-week-fade
brief: 126_rising-calm-thin-volume-stretch-fade
data-instruments: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 24d69b13a787
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, the last 7 days' total volume is light against the average daily volume of the 30 days before -> kept: the regime is added by code; "light" (no number given) becomes the conventional mean 7-day volume below the prior 30-day mean, a detector rule.
- Comparison: thinner stretches against lighter ones, and against ordinary days -> kept: the forecast is graded by the log volume ratio, and is judged against the coin's normal 2-day drift.
- Outcome: the price falls over the next 2 days, more the thinner the volume -> kept: a short position held 2 bars, sized by thinness.
- Verdict transfer: yes: the book shorts exactly in the idea's situation, sized by its thinness, over its 2-day horizon.
Forecast: `VolumeRatioComponent` measures the mean volume of bars t-6..t against the mean of bars t-36..t-7, the 30 days just before, with no overlap, in `log` form. A detector rule (ratio < 1) selects the thin-volume bars into the `mean_reversion` slot, and every other bar is flat. Code also adds the rising-calm vetoes. Inside the slot, ln(ratio) is negative. `standardise` (60/20) puts it on the forecast scale, and a clip at max 0 keeps it short only. The forecast is 0 at a ratio of 1 and grows more negative, smoothly, as the 7-day volume thins. Outside the situation it is 0.
Config: 126-01_calm-uptrend-thin-week-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The book's position-weighted excess return. On each window's non-overlapping 2-bar grid, take the bars with forecast < 0. For each, compute -(forecast/10) x (close[t+2]/close[t] - 1 - the coin's mean 2-day return over all its windows). Report the mean, with a t whose cases on the same day are summed into one piece of evidence.
- Supporting check: Among those cases, the correlation between |forecast| and the coin's excess 2-day return must be negative: thinner volume, larger fall.
- Confirm: The main measure's t is 2 or more, and the supporting correlation is below 0.
- Reject: The main measure's t is -2 or less, meaning thin stretches are followed by rises beyond the coin's drift.
- Inconclusive: Any main t between -2 and +2. A t of 2 or more with a correlation of 0 or above is also inconclusive. Fewer than 30 distinct case days is inconclusive whatever the t.
