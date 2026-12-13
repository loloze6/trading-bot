---
idea: 087-03_down-day-near-month-high
brief: 087_falling-agitated-near-month-high-fades
data-instruments: BCH, AVAX, XMR, INJ, GRT, DOGE, FIL, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, agitated market, on a day that closes below its open -> kept: the regime is added by code, and "close below open" is a detector rule on the bar's open-to-close drop
- Comparison: how near the close sits to the highest close of the past 30 days -> kept: the 30-day closing-high proximity, graded (nearer gives a larger short)
- Outcome: a larger fall over the next 3 days the nearer the close is to that high -> kept: a short held 3 bars, sized by nearness
- Verdict transfer: yes: the test bets and measures exactly that a nearer close on a down day in this regime is followed by a larger 3-day fall.
Forecast: The forecast is zero unless the bar is in the falling, agitated regime (added by code) and closes below its open. On those bars it is short. Its size follows the close's proximity to its 30-day closing high, 1 / (1 + percent below that high), taken from `DistanceFromHighComponent` (period 30, close, proximity). That proximity is standardised against its own past 60 values (about -10 at its usual level after negate), so it is larger at the high and shrinks smoothly as the close sits further below it. The forecast never goes above zero.
Config: 087-03_down-day-near-month-high_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: On each window's non-overlapping 3-bar grid, take the bars with a short forecast. Regress the coin's 3-bar forward return minus its normal drift on the forecast's size (|forecast|). Report the slope's t, with the cases of one day taken together.
- Supporting check: The mean drift-adjusted 3-bar return in the short's direction over those cases is above 0.
- Confirm: The slope is negative with t ≤ -2 (a larger short is followed by a larger fall beyond drift), and the supporting check passes.
- Reject: The slope is positive with t ≥ +2 (closes nearer the high are followed by smaller falls or by rises).
- Inconclusive: A slope t between -2 and +2, or a confirming slope whose supporting check fails. A verdict needs at least 100 independent cases spread over at least 100 days.
