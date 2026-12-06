---
idea: 100-02_recovered-fall-weeks-decline
brief: 100_calm-uptrend-shock-starts-slide
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 87c5186eb602
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a one-day fall that is large in usual moves and closes well above its low -> adapted: the brief's regime holds the trend and calm. "Large" (at least 2 usual moves, by convention) and "well above its low" (close in the upper half of the day's range) are a regime rule. Inside that rule the position is graded by the fall's size.
- Comparison: the fall against the coin's 30-day usual daily move -> kept: the day's return divided by the standard deviation of the last 30 daily returns.
- Outcome: the price declines over the next 20 days, more after larger falls -> kept: a short held 20 bars, sized by the fall in usual moves.
- Verdict transfer: yes: the test takes its positions only on the idea's shock days and holds them over the idea's horizon, so its result answers the idea directly.
Forecast: Positions exist only on a bar where two conditions hold together. The day's return must be at most -2 usual moves, a usual move being the standard deviation of the last 30 daily returns. The close must sit in the upper half of the day's high-low range. The added code applies the rising-calm regime on top. On such a bar the forecast is the day's return in usual moves, standardised against its own past 60 values. The standardise target is 4, so a typical day maps to about 4. A 2-usual-move fall then gives about -10, and a fall of about 3.75 usual moves or more reaches -20. The forecast is clipped at 0 from above, so it is short only. It grows more negative with the size of the fall and is 0 on every other bar. Each short is held 20 bars by the holding period.
Config: 100-02_recovered-fall-weeks-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The unusual move, measured on each case where the forecast rises on its short side by at least 2 points. It is the coin's 20-bar return from the signal bar's close, minus its normal 20-bar drift (holding the coin, all windows), counted in the short direction. Report its mean and its t, with cases on the same day taken together.
- Supporting check: Across the cases, the slope of the short-direction unusual move on the size of the fall in usual moves (the `shock` `last_history_value`, negated). This tests "the larger the fall, the larger the decline".
- Confirm: The mean unusual move is positive with t ≥ 2, and the slope is positive with t ≥ 2.
- Reject: The mean unusual move is negative with t ≤ -2, meaning prices rise beyond drift after these falls; or the slope is negative with t ≤ -2.
- Inconclusive: Any other result, including a t between -2 and 2 on either measure, and any result from fewer than 30 cases or fewer than 30 distinct days.
