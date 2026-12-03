---
idea: 081-02_falling-calm-decline-depth-high-close-fade
brief: 081_calm-downtrend-high-close-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d3495faf5f30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, calm market, a day closes in the upper half of its own range -> kept: a regime rule (close location in the bar's range above 0.5) inside the falling calm regime added by code.
- Comparison: the fall is larger the lower the coin's 60-day return -> kept: the short is graded by how negative the 60-day return is.
- Outcome: a fall over the next day -> kept: a short held 1 daily bar.
- Verdict transfer: yes: the test holds a short only on high-close days in falling calm markets, sized by the 60-day decline, and judges the next day's move.
Forecast: The forecast is computed only on days whose close sits above the middle of the day's high-low range. The regime detector selects those days, and code adds the falling calm vetoes. On all other days the forecast is 0. On selected days, the forecast is the coin's 60-day percent return, standardised against its last 60 values, then clipped at a maximum of 0. A 60-day fall therefore gives a short, about -10 at a usual-sized fall and up to -20 at twice that. A 60-day rise gives 0. The forecast is never positive.
Config: 081-02_falling-calm-decline-depth-high-close-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: For each case (a bar with forecast below 0), take the coin's next-bar return minus its mean daily return over all windows, in the short direction. The measure is the mean of these values over all cases. Its t uses cases of the same day summed into one piece of evidence.
- Supporting check: Split the cases at the median absolute forecast (deeper 60-day decline vs shallower). The deeper half's mean short-direction excess return minus the shallower half's must be above 0 (Welch t).
- Confirm: The main measure is positive with t >= 2 over at least 100 case-days, and the supporting check's difference is positive.
- Reject: The main measure is negative with t <= -2: high closes are followed by next days stronger than the coin's drift. Or the supporting check's difference has t <= -2: deeper declines give smaller falls.
- Inconclusive: Any main t between -2 and 2, or a confirming main measure whose check difference is not above 0 but not at t <= -2. Fewer than 100 case-days is also inconclusive, whatever the t.
