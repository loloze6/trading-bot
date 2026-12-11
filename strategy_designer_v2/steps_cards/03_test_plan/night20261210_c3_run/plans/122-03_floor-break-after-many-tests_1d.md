---
idea: 122-03_floor-break-after-many-tests
brief: 122_calm-uptrend-floor-break-slides
data-instruments: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 24d69b13a787
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: rising calm market, daily close below the lowest low of the prior 20 days -> kept: the regime line covers rising calm; the break is a detector rule on the close against the prior 20-day low.
- Comparison: the fall is larger the more prior-20-day lows came near the floor and closed back above it -> kept: the forecast is the count of floor touches that held (band 1 %, the catalogue convention), graded.
- Outcome: the coin falls over the next 5 days -> kept: short position, held 5 bars.
- Verdict transfer: yes: the test shorts exactly on such breaks, sized by the held-touch count, over the idea's 5 days.
Forecast: The position exists only on bars where the close is below the lowest low of the prior 20 days, inside the rising calm regime. On those bars the forecast is the negated count of the prior 20 bars whose low came within 1 % of that floor and whose close held above it. The count is standardised against its own past 60 values, taken on every bar, so a usual count gives about -10 and a heavily tested floor gives up to -20. The forecast is never positive and is 0 on every other bar.
Config: 122-03_floor-break-after-many-tests_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Each case is a short bet (a forecast drop of at least 2 points). For each case, take the coin's 5-bar return from the signal bar's close minus the coin's normal 5-bar drift over all windows, signed short. Report its mean and its t, with cases on the same day summed into one.
- Supporting check: Split the cases at the median of |forecast|. The larger-count half must have a larger mean unusual short move than the smaller half, as a difference above 0.
- Confirm: The idea is confirmed when both hold: - the mean unusual short move is above 0 with a t of 2 or more; - the supporting check passes.
- Reject: The mean unusual short move has a t of -2 or less, meaning the coin rises more than its drift after such breaks.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a confirming main measure whose supporting check fails. The verdict also needs at least 30 cases on at least 30 distinct days; with fewer, the result is inconclusive.
