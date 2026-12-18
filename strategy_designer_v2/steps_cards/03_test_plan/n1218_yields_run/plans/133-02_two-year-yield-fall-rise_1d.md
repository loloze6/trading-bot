---
idea: 133-02_two-year-yield-fall-rise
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
- Situation: the 2-year yield's fall over the past 20 days -> kept: `YieldChangeComponent` (2y, 20 bars), sign flipped so a fall reads positive, graded by its size.
- Comparison: against its usual 20-day change over the past year -> kept: `standardise` divides by the mean absolute 20-day change of the prior 365 daily values.
- Outcome: the coin rises over the next 20 days -> kept: each bet is held 20 daily bars, long after falls and short after rises.
- Verdict transfer: yes: the forecast is exactly the idea's scaled yield fall, and the return is read at its stated horizon.
Forecast: The forecast starts from the change in the US 2-year Treasury yield over the last 20 daily bars, in percentage points (`YieldChangeComponent`, period 20, maturity 2y). This change is divided by the mean absolute size of the same 20-day change over the 365 bars before the current bar, and multiplied by 10 (`standardise`, window 365, min_periods 91, capped at ±20). It is then negated. The forecast is positive and long when the yield has fallen, and negative and short when it has risen. It is 0 when the yield is unchanged. Its size grows linearly with the fall or rise measured in usual 20-day changes: about ±10 at a usual-sized move, up to ±20 at twice usual or more. There is no regime, because the idea is a graded "the more, the more" relation.
Config: 133-02_two-year-yield-fall-rise_1d_config.json
Criterion:
- Horizon: 20 bars
- Main measure: - Sample: on each window's non-overlapping grid (bars 0, 20, 40, …, with t+20 inside the window), take each coin's 20-bar return close[t+20]/close[t] − 1, minus that coin's mean 20-bar return over all windows (holding the coin). - Cases: average these excess returns across the coins at each grid date, because the signal is the same for every coin on a date, so one date is one case. - Test: regress that date-level excess return on the date's `forecast`, before costs. The measure is the t of the slope.
- Supporting check: none
- Confirm: The slope is positive with t ≥ 2.0, over at least 100 grid dates. Larger past yield falls are then followed by larger 20-day excess coin returns, and rises by smaller ones.
- Reject: The slope is negative with t ≤ −2.0, over at least 100 grid dates. Coins then do better after unusual yield rises than after unusual falls.
- Inconclusive: Any slope with t between −2.0 and 2.0 neither confirms nor rejects, including a slope near zero. So does any result with fewer than 100 independent grid dates.
