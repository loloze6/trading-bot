---
idea: 133-02_lower-sweep-reclaim-reversal
brief: 133_intraday-stop-sweep-reversal
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 4h bar's low goes below the lowest low of the previous 24 hours (6 bars), and the bar closes back above that low -> kept: a regime rule fires when the reclaimed-pierce depth is above 0, which means low below the prior 6-bar low and close at or above it.
- Comparison: none -> kept
- Outcome: price rises over the next 12 hours (3 bars), more for a deeper pierce and a firmer close back -> kept: inside the regime the long forecast grows with the pierce depth and with the close's margin above the low.
- Verdict transfer: yes: the book is long only on sweep-and-reclaim bars, sized by the two strengths the idea names, and holds for the idea's 3-bar horizon.
Forecast: The regime detector selects `mean_reversion` only on a bar whose low pierced the lowest low of the prior 6 bars and whose close is back at or above it. It does this with `ReclaimedPriorLowPierceDepthComponent` (period 6) above 0. Every other bar is flat. Inside the regime the forecast is the equal-weight mean of two standardised, non-negative parts: - Pierce depth: how far the bar's low went below the prior 6-bar low, in percent of that low (`ReclaimedPriorLowPierceDepthComponent`, period 6, base percent). - Close margin: how far the close sits above the prior 6-bar low, in percent (`DistanceFromHighComponent`, extreme low, source high, exclude_current 1, period 6). Each part is standardised over 60/20 and clipped at 0. The forecast is positive inside the regime and zero outside it. It grows with a deeper pierce and a firmer close back, and is never short.
Config: 133-02_lower-sweep-reclaim-reversal_4h_config.json
Criterion:
- Horizon: 3 bars
- Main measure: Per case (a long bet on a sweep-and-reclaim bar, once per 3-bar grid cell), take the coin's 3-bar return from the signal bar's close minus the coin's mean 3-bar return over all windows (holding). Report its mean and its t, with cases of one day summed together.
- Supporting check: Split the cases at the median forecast. The mean excess 3-bar return of the larger-forecast cases minus that of the smaller-forecast cases must be above 0.
- Confirm: The mean excess return is above 0 with t ≥ 2, and the supporting check passes (larger forecasts are followed by a larger excess rise).
- Reject: The mean excess return is below 0 with t ≤ -2.
- Inconclusive: Inconclusive in three cases: |t| < 2; t ≥ 2 but the larger-forecast half does not beat the smaller half; or fewer than 100 cases spread over at least 50 distinct days.
