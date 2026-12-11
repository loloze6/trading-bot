---
idea: 127-01_early-rise-heavy-volume-continues
brief: 127_rising-volume-burst-depends-on-stretch
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising market, a day traded on heavier volume than its 30-day average, closing near its 20-day mean in units of its 20-day swing -> kept: the rising trend is the header regime; "volume above its 30-day average" is a regime rule; inside it the forecast is graded by the volume multiple and by how near the close is to the mean.
- Comparison: heavier volume and a close nearer the mean give a larger rise; brief: early bursts against ordinary days -> kept: the forecast grows with both, and its gains are judged against simply holding the coin.
- Outcome: a larger rise over the next 5 days -> kept: long only, held 5 bars.
- Verdict transfer: yes: the book is long only on rising, heavier-volume days, sized by volume and nearness to the mean, and judged on the 5 days that follow.
Forecast: Positive only on rising-regime days whose volume is above the mean of the prior 30 days' volume; zero on every other bar. The forecast is the equal-weight mean of two standardised (60-bar window, 20 minimum) positive measures. The first is the day's volume over its prior 30-day mean. The second is the close's proximity to its 20-day SMA, computed as 1/(1 + distance above the SMA in 20-day return standard deviations); it is 1 at or below the mean and falls as the close stretches above it. A heavier day, or a close nearer the mean, gives a larger long. The forecast is never negative.
Config: 127-01_early-rise-heavy-volume-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Take one non-overlapping 5-bar grid per window. For each cell whose first bar has a forecast above 0, compute the coin's 5-bar return from that close minus the coin's mean 5-bar return over all its windows. Measure the mean of these excesses and their t, with the cases of one day taken together.
- Supporting check: Compare the same excess between cases at or above the median forecast and cases below it (high minus low). The check passes if the difference is above 0.
- Confirm: Mean excess above 0 with t ≥ 2.0, and the supporting check passes.
- Reject: Mean excess below 0 with t ≤ -2.0.
- Inconclusive: Any t between -2.0 and 2.0, or a confirming t with a failed check. The test also needs at least 30 independent cases (grid cells in the situation) across coins and windows; with fewer it is inconclusive.
