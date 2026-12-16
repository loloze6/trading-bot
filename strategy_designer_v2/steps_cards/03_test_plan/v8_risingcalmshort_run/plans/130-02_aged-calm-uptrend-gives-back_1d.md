---
idea: 130-02_aged-calm-uptrend-gives-back
brief: 130_young-calm-uptrend-drift-premium
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: d87eb19406af
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rising calm market, aged by the days spent in it -> adapted: the regime (rising calm) is the condition; inside it, the forecast is graded by min(days above the 200-day mean, days with the 90-day swing under its past year's median).
- Comparison: older calm uptrends against younger ones -> kept: the size of the position grows with the state's age, so older states are compared with younger ones through that size.
- Outcome: a larger fall over the next 20 days the older the state -> kept: a short position that grows with age, held 20 bars, judged against holding the coin.
- Verdict transfer: yes: the forecast is exactly the state's age inside the state, so a 20-day excess return that falls with age confirms the idea, and one that rises with age rejects it.
Forecast: One indicator, `BelowAverageAgitatedAgeComponent` with `trend_side` "above" and `swing_side` "calm". Its settings are the regime's own numbers: SMA 200, swing 90, a year of 365, a cap of 365 bars and offset 0. It gives the number of consecutive days the coin has been both above its 200-day mean and in a calm 90-day swing, which is the age of the calm uptrend. It is standardised over its past 365 values (min_periods 91) and then negated. So the forecast is short and grows in size by one step each further day the state lasts: about 2 to 3 points when the state has just formed, and up to the cap of -20 for very old states. The regime line (rising calm, added by code) keeps the forecast at 0 outside the state. It is never positive.
Config: 130-02_aged-calm-uptrend-gives-back_1d_config.json
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The cases are the bars on a non-overlapping 20-bar grid in each window where the forecast is not 0, with their regime_trend "rising" and regime_agitation "calm". For each case, take the coin's 20-bar forward return minus that coin's mean 20-bar return over all its windows. Regress this excess return on the state's age (calm_uptrend_age last_history_value). The t of the slope is computed with the cases of one day taken together.
- Supporting check: The mean excess 20-bar return of the oldest third of cases (by age) is below 0.
- Confirm: The slope's t is -2 or lower (excess return falls as the state ages), and the oldest third's mean excess return is below 0.
- Reject: The slope's t is +2 or higher (excess return rises as the state ages).
- Inconclusive: Any of these is inconclusive: - a slope t between -2 and +2; - a slope t of -2 or lower while the oldest third's mean excess return is 0 or above; - fewer than 30 independent cases, or cases on fewer than 30 distinct days.
