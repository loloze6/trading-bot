---
idea: 098-02_up-day-high-close-giveback
brief: 098_rising-calm-strong-close-giveback
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: an up day in a rising, calm market, closing near its high within its range -> adapted: the up day is a regime rule (one-day return above 0), with the brief's rising calm regime added by code; the close's location in the day's range is graded, and nothing is held on down days.
- Comparison: up days that close nearer the high against up days that close lower in their range -> kept: the forecast's size follows the close location across all up days.
- Outcome: a larger fall over the next two days -> kept: the short is held 2 bars and judged on the drift-adjusted 2-bar return.
- Verdict transfer: yes: the test measures exactly the idea's gradient (close location on up days against the 2-day fall) inside its regime, with nothing replaced.
Forecast: Positions exist only on up days, defined by the regime rule that the one-day price change is above 0. Outside rising calm markets, the code's vetoes keep the book flat. On those up days the component is CloseLocationInRangeComponent (reference "low"), which reads 0 at the day's low and 1 at its high. It is standardised over 60 bars (min 20), so it averages about +10 and is capped at 20. It is then negated. The forecast is therefore always short or zero, never long. Its size grows linearly with how near the close sits to the day's high: a close at mid-range gives about -7 and a close at the high about -14 to -20. A down or flat day, or any bar outside the regime, gives 0.
Config: 098-02_up-day-high-close-giveback_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The cases are the bars on the non-overlapping 2-bar grid of each window where the forecast is below 0. For each case, take the coin's 2-bar forward return close[t+2]/close[t]-1 minus the coin's mean 2-bar return over all windows (holding). Regress that drift-adjusted return on abs(forecast) and report the t of the slope.
- Supporting check: The mean drift-adjusted 2-bar return of the top third of cases by abs(forecast) must be below 0, so the strong closes actually give back and the gradient does not come only from the low-location end.
- Confirm: The slope is negative with t ≤ -2 (a larger fall the nearer the close is to the high), and the supporting check's mean is below 0.
- Reject: The slope is positive with t ≥ +2 (strong closes are followed by higher returns than weak-closing up days).
- Inconclusive: Any slope with abs(t) < 2, or a negative slope with t ≤ -2 whose top-third mean is not below 0. At least 100 cases, spread over at least 60 distinct days, are needed; with fewer the result is inconclusive.
