---
idea: 099-01_depth-below-recent-high-continues
brief: 099_choppy-calm-depth-below-high-falls
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84986dbe897f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin in a choppy calm market, its close below its 30-day highest close -> kept (the regime line confines the book; the depth is measured as stated)
- Comparison: the depth below the 30-day highest close, as a percentage -> kept
- Outcome: a larger fall over the next 5 days the deeper the slide -> adapted: the position is graded by depth, short only, and held 5 bars
- Verdict transfer: yes: the forecast is the idea's own depth in percent, inside its regime, and is tested on its own 5-day horizon.
Forecast: One indicator, `DistanceFromHighComponent` (period 30, source close, bar t included, form percent). It gives (close − highest close of the last 30 days) / that high × 100. This is 0 at a new high and more negative the deeper the close sits below the high. `standardise` (window 60, min_periods 20) scales it against its own past absolute size, so a usual depth reads about −10, capped at −20. The forecast is never positive, so the book is short only. It is zero at the 30-day high, and the short grows in proportion to the depth. Step 3's code adds the choppy-calm regime, and the book is flat outside it.
Config: 099-01_depth-below-recent-high-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use in-regime bars with a recorded forecast, on the non-overlapping 5-bar grid of each window. Regress each coin's 5-bar forward return, minus that coin's mean 5-bar return over all windows (holding), on the bar's forecast. Read the slope's t, with cases of the same day taken together.
- Supporting check: On the same grid, compare the deepest third of cases (most negative forecast) with the shallowest third. The deepest third must have a lower mean excess 5-bar return (Welch difference, deepest minus shallowest, below 0).
- Confirm: The slope is positive with t ≥ 2 (a deeper, more negative forecast is followed by a lower excess return), and the supporting check's difference is below 0.
- Reject: The slope is negative with t ≤ −2 (deeper slides are followed by higher excess returns, i.e. a rebound).
- Inconclusive: Any slope with |t| < 2, or a confirming slope whose supporting check fails. A test with fewer than 100 grid cases in the regime, or cases spread over fewer than 6 coins, is also inconclusive.
