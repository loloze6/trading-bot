---
idea: 075-02_falling-calm-down-stretch-falls
brief: 075_falling-calm-two-way-stretch-carry
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: d3495faf5f30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a close stretched far below its 20-day average, measured against the coin's usual daily swing, in a falling, calm market -> adapted: "far below" is a regime rule (the distance from the 20-day SMA is at most -2 usual daily moves, the common two-swing convention), and the code adds falling calm; inside the rule the position is graded by the depth
- Comparison: the deeper the stretch, the larger the fall -> kept: the short grows with the standardised distance below the average
- Outcome: further fall over the next 10 days -> kept: a short held 10 daily bars
- Verdict transfer: yes: the test shorts only far-below stretches in falling calm markets, sized by depth over 10 days, so its result is the idea's result.
Forecast: The forecast uses one indicator: the distance of the close from its 20-day simple average, divided by the standard deviation of the last 20 daily returns (MovingAverageDistance, period 20, sma, usual_moves, vol_period 20). The code's falling-calm vetoes and one regime rule keep the book flat unless this distance is at most -2 usual moves. Inside that situation the forecast is the distance standardised against its own past 60 values (window 60, min_periods 20) and clipped at 0. It is therefore always short there, and the short grows as the stretch deepens: about -10 at the threshold and up to -20 for the deepest stretches. Outside the situation the forecast is 0.
Config: 075-02_falling-calm-down-stretch-falls_1d_config.json
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Per case (a short bet, read once per 10-bar grid cell of each window), the coin's 10-bar return from the signal's close minus its normal 10-bar drift over all windows, signed short. Its mean and t are computed with cases on the same day summed.
- Supporting check: Among cases, those with |forecast| above the cases' median have a larger mean signed unusual move than those below it (difference, deep minus shallow, above 0).
- Confirm: The mean signed unusual move is positive with t >= 2, over at least 30 independent cases, and the deep-minus-shallow difference is above 0.
- Reject: The mean signed unusual move is negative with t <= -2, over at least 30 independent cases; that means prices rose after far-below stretches.
- Inconclusive: The result is inconclusive if t is between -2 and 2, if t >= 2 but the deep-minus-shallow difference is not above 0, or if there are fewer than 30 independent cases.
