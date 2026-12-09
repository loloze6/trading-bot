---
idea: 114-02_young-fall-bounce-given-back
brief: 114_young-downtrend-keeps-sliding
data-instruments: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d16e46c2f380
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, a coin rose over the past 5 days, early in its falling state -> kept: the regime `falling` (close under its 200-day mean for 20+ days) is added by code, and the forecast is the 5-day rise times 1/(1 + days since the falling state began).
- Comparison: larger rise and fewer days since the fall began against smaller rise and an older fall -> kept: both strengths grade the size of the short, and the youth weight shrinks as the state ages.
- Outcome: the coin falls over the next 10 days, more so the larger and younger -> kept: the book is short for a 10-bar horizon, sized by that product.
- Verdict transfer: yes: the short's gain against holding tests exactly whether larger rises in younger falling states are followed by larger 10-day falls.
Forecast: One component, `RiseTimesBelowAverageRunYouthComponent`, with rise_period 5, ma_period 200, min_run 20, max_bars 365 and form "rise". It computes the 5-day percent rise, clipped at 0, times 1 / (1 + n − 20). Here n is the run of closes under the 200-day SMA, so n − 20 is the number of days since the falling state began. The value is then standardised and negated. The forecast is negative (short) only when the coin rose over the last 5 days. The short is larger the bigger that rise is and the younger the falling state is. The forecast is zero when the coin did not rise. Code keeps the book flat outside the falling regime.
Config: 114-02_young-fall-bounce-given-back_1d_config.json
Regime: falling (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The measure uses the non-overlapping 10-bar grid of each window, on bars in the falling regime where the forecast is below 0. Each case is scored as (−forecast / 10) × −(10-bar return − the coin's mean 10-bar return over all windows), so a short that beats holding scores positive. The result is the mean of these scores with its t, with cases on the same day summed together.
- Supporting check: Among the cases, the younger half by days since the falling state began (recomputed from closes as n − 20) must have a larger mean score than the older half.
- Confirm: The main measure's mean is positive with t ≥ 2, and the younger half's mean score exceeds the older half's.
- Reject: The main measure's mean is negative with t ≤ −2: the bounces were not given back, compared with holding.
- Inconclusive: Any t between −2 and 2. A t ≥ 2 whose supporting check fails is also inconclusive. A result needs at least 30 cases falling on at least 30 distinct days; fewer than that is inconclusive.
