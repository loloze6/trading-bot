---
idea: 134-01_calm-failed-rebound-slide
brief: 134_calm-failed-rebound-slide-continues
data-instruments: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a calm market, a one-day fall that is sharp against the coin's usual daily move, two days back -> kept: the calm regime comes from the header, and a regime rule requires the fall day t-2 to be at least 2 usual daily moves (the conventional 2-sigma).
- Comparison: the close two days later against the fall day's close, in usual daily moves -> kept: the 2-day return to bar t is divided by the 20-day return deviation, and only a close below the fall day's close counts.
- Outcome: the coin falls over the next ten days, more the deeper the slide -> adapted: "after X" becomes "while X" (the bar two days after the fall), the short is graded by the slide's depth, and it is held 10 bars.
- Verdict transfer: yes: the book shorts exactly the sharp-fall-then-slide bars in calm markets, sized by the slide, over the idea's ten days.
Forecast: Two conditions decide when a position can exist. The code-added calm regime must hold, and a regime rule must find that the bar two days ago fell by at least 2 usual daily moves. That fall is read by VolatilityScaledReturnComponent with period 1, vol_period 20 and lag 2, at a value of -2 or lower. On those bars the forecast is the 2-day return to today's close in usual daily moves (VolatilityScaledReturnComponent, period 2, vol_period 20). This value is standardised (window 60, min_periods 20) and then clipped at a maximum of 0. The forecast is negative (short) when today's close sits below the fall day's close, and its size grows linearly with the depth of the slide. It is 0 after a rebound and on every other bar, so the book is short only.
Config: 134-01_calm-failed-rebound-slide_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The slope of the coin's 10-bar return minus its normal 10-bar drift (its mean 10-bar return over all windows), regressed on the forecast. The regression covers every bar whose regime is mean_reversion, both slides (forecast < 0) and rebounds (forecast 0). On each coin, a bar whose 10 bars overlap an earlier case's 10 bars is dropped. The slope's t is read with the cases of one day taken together.
- Supporting check: The mean excess 10-bar return on the bars with forecast < 0 is negative, so the short earns against holding the coin.
- Confirm: The slope is positive with t ≥ 2: a more negative forecast is followed by a lower excess return. The supporting check must also hold: the mean excess return of the short cases is below 0.
- Reject: The slope is negative with t ≤ -2: deeper slides are followed by higher excess returns.
- Inconclusive: A slope t between -2 and 2 is inconclusive, as is a confirming slope whose supporting check fails. A decision also needs at least 60 independent bars with regime mean_reversion, of which at least 30 have forecast < 0. Below that count the result is inconclusive.
