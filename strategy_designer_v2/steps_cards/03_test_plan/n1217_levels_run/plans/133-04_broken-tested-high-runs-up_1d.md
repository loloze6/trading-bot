---
idea: 133-04_broken-tested-high-runs-up
brief: 133_repeated-tests-wear-out-levels
data-instruments: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a close above a high the coin turned down from several times in 90 days -> adapted: "several" becomes a regime of at least 3 swing-high touches within 2 % of the nearest swing high below the close, and the break is read on the bar of the cross.
- Comparison: more touches before the break against fewer -> kept: the forecast is graded by the touch count of the crossed level, times the close's margin above it.
- Outcome: keeps rising over the next 5 days, more after more touches -> kept: the position is long, held 5 bars, and sized with the touch count.
- Verdict transfer: yes: the long bets exist only on breaks of levels touched 3 or more times, and they grow with the count, so the test's result is the idea's result.
Forecast: The regime detector selects a bar only when the nearest swing high below the close has at least 3 swing highs within 2 % of it. This uses `SwingHighClusterCountComponent` on highs over the last 90 bars before the bar, with 2 bars on each side of a swing. On every other bar the book is flat. Inside that regime the forecast is `ResistanceBreakTouchCountComponent` over 90 bars (side 2, band 2 %, cross_period 1). It is non-zero only on the bar whose close crosses above a swing-high close it was at or under the bar before. Its value is the touch count of that crossed level times the close's percent margin above it. It is standardised over its past 90 values, so it is never negative (long only). It is 0 when no level was crossed, and grows with the number of times the level held and with how far the close has cleared it.
Config: 133-04_broken-tested-high-runs-up_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: For each case (a bet: the forecast rising by at least 2 points, one per 5-bar grid cell), the coin's 5-bar return from the signal's close minus the coin's mean 5-bar return over all windows (holding). The t of the mean of these excess returns uses cases of the same day summed together.
- Supporting check: Across the cases, the slope of the excess 5-bar return on the touch count of the crossed level is above 0.
- Confirm: The mean excess 5-bar return is above 0 with t ≥ 2, and the touch-count slope is positive.
- Reject: The mean excess 5-bar return is below 0 with t ≤ -2 (the breaks are reversed).
- Inconclusive: Any t between -2 and 2, or a confirming t with a slope at or below 0. At least 30 cases on at least 30 distinct days are needed; fewer gives no verdict.
