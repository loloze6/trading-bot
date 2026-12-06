---
idea: 097-02_large-rise-strong-close-fade
brief: 097_choppy-calm-strong-close-fades
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, an up day that closes near its high -> adapted: the regime comes from the header; "up day closing near its high" is a detector rule (close in the top quarter of the day's range, rise above 0), with nothing held outside it.
- Comparison: a larger fall than the coin otherwise shows, growing with the rise against the 30-day average daily range -> kept: the forecast is graded by the day's rise in 30-day mean daily ranges and judged against the coin's normal drift.
- Outcome: the price falls over the next 2 days -> kept: a short is held 2 bars.
- Verdict transfer: yes: the book shorts only on the idea's days, sized by the idea's own strength, over its 2-day horizon, so its result on those cases is the idea's.
Forecast: The forecast is zero on every bar outside the choppy, calm regime, which code adds. It is also zero on any day that does not close up with the close in the top quarter of its range. On such a day the forecast is short. Its size is the day's close-to-close rise divided by the mean daily high-low range of the last 30 days (`BreakoutInMeanRangesComponent`: period 1, base_period 30, source "close"). That value is standardised over its past 60 values, then negated and clipped at 0, so it is never long. The larger the rise against the usual daily range, the larger the short, up to -20.
Config: 097-02_large-rise-strong-close-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The unusual move on the cases. A case is each short signal (a forecast rise of at least 2 points on the short side), read once per 2-bar grid cell. The move is the coin's 2-bar return after the signal, minus its normal 2-bar drift, taken on the short side. Its t treats the cases of one day as one piece of evidence.
- Supporting check: Cases whose forecast is larger than the median case forecast in absolute value have a larger mean unusual move than the cases below that median (Welch t ≥ 1).
- Confirm: The main measure has a mean unusual move above 0 with t ≥ 2, and the supporting check passes.
- Reject: The main measure has a mean unusual move below 0 with t ≤ -2: up days that close near their high rise further, beyond drift.
- Inconclusive: Anything else is inconclusive. That covers a t between -2 and 2, and a main measure that confirms while the check fails. At least 30 distinct case days are needed across all coins and windows; with fewer, the result is inconclusive.
