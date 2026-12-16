---
idea: 131-03_calm-uptrend-raw-down-day-continues
brief: 131_rising-calm-raw-day-return-carries
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 2f0d204ad899
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a one-day percentage fall in a rising calm market, larger or smaller -> adapted: the fall is graded (the bigger the fall, the bigger the short); the regime header keeps the rising calm condition; the standardise step sizes it against the coin's own past moves.
- Comparison: a larger fall against a smaller one (no fall as the baseline) -> kept
- Outcome: the price falls more over the next 7 days -> kept
- Verdict transfer: yes: a short sized by the day's fall, held 7 days, earns more after larger falls only if the idea holds, and earns less if it fails.
Forecast: The forecast is the coin's one-day close-to-close return in percent (`PriceEvolutionOnPeriodComponent`, `comparison_period` 1). It is standardised against the mean absolute value of its previous 60 daily readings (target 10, cap 20), then clipped at a maximum of 0. It is zero on up and flat days. On down days it is negative, a short that grows linearly with the size of the day's fall, up to -20. Step 3's code adds the rising calm regime, so the book holds nothing outside that regime.
Config: 131-03_calm-uptrend-raw-down-day-continues_1d_config.json
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: Use the bars where `regime_trend` is rising and `regime_agitation` is calm, on a non-overlapping 7-bar grid in each window. Take each bar's 7-bar forward return minus the coin's mean 7-bar return over all windows. Regress that excess return on the bar's forecast, up days included at forecast 0. Measure the t of the slope, pooling all coins. The idea predicts a positive slope: a more negative forecast is followed by a more negative excess return.
- Supporting check: none
- Confirm: The slope is positive with t >= 2, before costs, measured against holding the coin.
- Reject: The slope is negative with t <= -2.
- Inconclusive: A t between -2 and 2 is inconclusive. So is a test with fewer than 30 grid cases with a forecast below 0, or fewer than 60 grid cases in total in the regime.
