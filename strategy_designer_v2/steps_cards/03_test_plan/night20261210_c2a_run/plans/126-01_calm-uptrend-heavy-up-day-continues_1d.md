---
idea: 126-01_calm-uptrend-heavy-up-day-continues
brief: 126_rising-calm-volume-burst-continues
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: an up day on volume above the coin's own 30-day average, in a rising calm market -> kept: the regime detector's rule (up close and volume over its prior 30-day mean) sets when a position exists; the header regime is added by code.
- Comparison: that day's volume against the 30-day average, and the heavier the larger -> adapted: the threshold is graded as the excess of the volume ratio over 1, zero at the edge.
- Outcome: a rise over the next 5 days, larger with heavier volume -> kept: the position is long, held 5 bars, sized by the volume excess.
- Verdict transfer: yes: the test bets only on those up days in that regime, sizes by the burst, and holds for the idea's 5 days.
Forecast: The forecast is non-zero only on bars where two conditions hold. Bar t must close above bar t-1. Its volume must be above the mean of the prior 30 days' volumes, bar t excluded. Code also confines it to rising calm bars. On those bars the forecast is the centred volume ratio, volume[t] / mean(volume[t-30..t-1]) − 1, standardised against its own past 60 values (target 10, cap 20). It is clipped at 0, so the book is long only. It is 0 at the threshold and grows linearly with the burst, up to the cap of 20. On every other bar it is 0 (flat).
Config: 126-01_calm-uptrend-heavy-up-day-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: A case is a bet: the forecast rises by at least 2 points. Each case is read once per 5-bar grid cell of its window. For each case, take the coin's 5-bar return from the case bar's close and subtract the coin's mean 5-bar return over all its windows (holding the coin). The measure is the mean of these excess returns before costs, with a t-statistic in which the cases of one day are summed into one piece of evidence.
- Supporting check: Split the cases at the median forecast. The mean excess return of the upper half minus that of the lower half must be above 0 (the heavier the burst, the larger the rise).
- Confirm: The mean excess return is above 0 with t ≥ 2, and the upper-half minus lower-half difference is above 0.
- Reject: The mean excess return is below 0 with t ≤ -2 (the rise stalls or gives back after volume bursts).
- Inconclusive: Any t between -2 and 2 is inconclusive. A t ≥ 2 with the upper-half minus lower-half difference at or below 0 is also inconclusive. So is a result from fewer than 30 cases, or cases on fewer than 30 distinct days.
