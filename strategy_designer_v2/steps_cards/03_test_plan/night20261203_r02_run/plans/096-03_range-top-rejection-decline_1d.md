---
idea: 096-03_range-top-rejection-decline
brief: 096_choppy-calm-upper-wick-fades
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84986dbe897f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, the day's high reaches the 30-day highest high and the close falls back below it -> kept: the regime line adds choppy calm, and two detector rules (high at or above the prior 30-day high, close below it) select the bar; all other bars are flat.
- Comparison: the upper shadow against the average daily range of the past 30 days -> kept: the shadow in mean daily ranges of the prior 30 days grades the position.
- Outcome: the coin falls over the next 3 days, more for a longer shadow -> kept: short only, held for 3 daily bars.
- Verdict transfer: yes: the test bets short only on the stated rejection days in the stated regime, sized by the stated shadow ratio, over the stated 3-day horizon.
Forecast: The forecast is computed only on bars inside the choppy calm regime where today's high is at or above the highest high of the prior 30 days and the close is below that level. On those bars it is the upper shadow, high minus the larger of open and close, divided by the mean daily range of the prior 30 days. This value is standardised against its own past 60 values (target 10, cap 20) and negated. The forecast is therefore short only, and it grows smoothly with the shadow's length (about -10 for a typical shadow, up to -20). On every other bar the forecast is 0.
Config: 096-03_range-top-rejection-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The unusual move per case, measured in the short direction. A case is a short bet, read once per cell of a non-overlapping 3-bar grid in each window. The move is the coin's 3-bar return from the signal bar's close, minus the coin's mean 3-bar return over all windows, with the sign flipped. Its mean over the cases gives a t, computed with cases on the same day summed into one.
- Supporting check: Split the cases at the median of |forecast|. The mean short-direction unusual move of the upper half, minus that of the lower half, gives a Welch t.
- Confirm: Both conditions must hold: - The main t is 2 or more, with a positive mean. - The supporting check's t is above 0.
- Reject: The main t is -2 or less, meaning the coin rises more than its drift after these days. Alternatively, the main t is 2 or more but the supporting check's Welch t is -2 or less, meaning longer shadows are followed by smaller falls.
- Inconclusive: Any other result is inconclusive, including a main t between -2 and 2 and a mean near zero. Fewer than 30 independent case-days, all coins and windows together, is inconclusive whatever the t.
