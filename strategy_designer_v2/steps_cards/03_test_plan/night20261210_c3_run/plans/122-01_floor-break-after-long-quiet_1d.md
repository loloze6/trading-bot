---
idea: 122-01_floor-break-after-long-quiet
brief: 122_calm-uptrend-floor-break-slides
data-instruments: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 24d69b13a787
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a daily close below the lowest low of the previous 20 days -> adapted: "after the break" made "while the close sits below that low"; the regime detector holds it as a condition, and the code adds rising calm.
- Comparison: the fall is larger the longer the coin went without such a break -> kept: the position grows with the bars since the previous 20-day low break.
- Outcome: the coin falls over the next 5 days -> kept: a short held 5 bars, judged against the coin's normal drift.
- Verdict transfer: yes: the forecast is short only on floor-break bars in rising calm and is sized by the quiet stretch before the break, so a confirm or a reject of its 5-day short gains is a confirm or a reject of the idea.
Forecast: The regime detector keeps the book flat except on bars whose close is below the lowest low of the 20 prior bars. On those bars it reads `DistanceFromHighComponent` (period 20, low side, highs and lows, bar t excluded) and requires a value below 0. Code adds the rising-calm vetoes. Inside that regime the forecast is minus the standardised bars-since-low-break: `BarsSinceLowBreakComponent` with period 20 and max_bars 120, which is the length of the quiet stretch the break ended. It is divided by its mean absolute value over the prior 140 bars and scaled to 10. It is short and larger in size the longer the coin went without a break: about -10 for a usual quiet stretch, up to -20. The forecast is clipped at 0 so it is never long, and it is 0 outside the break bars.
Config: 122-01_floor-break-after-long-quiet_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: For each case (a short bet, read once per 5-bar grid cell), take the coin's 5-bar return from the signal's close, minus its normal 5-bar drift over all windows, in the short direction. Report the mean of this unusual move and its t, with cases on the same day summed into one, before costs.
- Supporting check: The slope of the per-case unusual move (short direction) on the case's raw `quiet_age` value (`last_history_value`) is positive.
- Confirm: The main measure's mean unusual move is positive with t ≥ 2, and the supporting slope is positive with t ≥ 1.
- Reject: The main measure's mean unusual move is negative with t ≤ -2: the coin rises against the short beyond its drift after the breaks.
- Inconclusive: Any main t between -2 and 2, or a confirming main measure whose slope check fails. It is also inconclusive with fewer than 30 cases or fewer than 20 distinct days.
