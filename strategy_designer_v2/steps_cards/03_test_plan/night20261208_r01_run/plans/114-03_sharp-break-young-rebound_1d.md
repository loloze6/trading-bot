---
idea: 114-03_sharp-break-young-rebound
brief: 114_young-downtrend-keeps-sliding
data-instruments: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin in a falling market, few days since its falling state began, deep fall over the past 30 days -> adapted: "falling" is the regime the code adds; inside it, youth and depth are graded strengths, not thresholds.
- Comparison: younger and deeper falls against older and shallower ones -> kept: the forecast falls as the state ages and rises as the 30-day fall deepens.
- Outcome: the coin rises over the next 20 days, more so the younger and deeper the fall -> kept: horizon 20 daily bars.
- Verdict transfer: yes: the forecast is the idea's two graded factors inside the idea's own regime, judged on the idea's horizon.
Forecast: The forecast is the equal-weight mean of two components and is computed only in the falling regime. - Age: `MovingAverageAgeComponent` (period 200, max_bars 120). In the falling state this reads -n, where n is the run of closes under the 200-day SMA (at least 20, capped at 120). n minus 20 is the number of days since the falling state began. It is standardised over 320 bars, so it is negative and grows in size as the state ages. - Depth: the 30-day return (`PriceEvolutionOnPeriodComponent`, 30). It is standardised over 60 bars, negated, then clipped at 0, so it is positive and grows with the depth of the 30-day fall, and is 0 when the coin rose. - Combined: the forecast is positive when the fall is deep relative to the state's age, so a young state with a deep fall gives a large long. An old state with a shallow fall gives a negative forecast (short). The size changes continuously in both factors. - Outside the falling regime the forecast is 0.
Config: 114-03_sharp-break-young-rebound_1d_config.json
Regime: falling (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The sample is bars with `regime_trend` = falling and a non-zero forecast, taken on a non-overlapping 20-bar grid in each window. On these bars, regress the coin's 20-bar forward return minus its mean 20-bar return over all windows on the forecast. The measure is the slope's t-statistic, with cases on the same day summed together.
- Supporting check: Over the same cases, the mean drift-adjusted 20-bar return of the top forecast quintile must be above that of the bottom quintile.
- Confirm: The slope's t is +2 or more and the supporting check passes (top quintile above bottom quintile).
- Reject: The slope's t is -2 or less, which means younger and deeper falls are followed by weaker 20-day moves, as the brief's own theory says.
- Inconclusive: A slope t between -2 and +2, or t of +2 or more with the supporting check failing. At least 100 independent grid cases are needed; with fewer, the result is inconclusive whatever the t.
