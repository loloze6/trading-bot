---
idea: 127-02_heavy-volume-less-stretch-rises
brief: 127_rising-volume-burst-depends-on-stretch
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising market, a day traded on heavier volume than the coin's 30-day average -> kept: a regime condition. The regime line adds rising, and a detector rule adds this day's volume over its prior 30-day mean above 1.
- Comparison: the less the close is stretched above its 20-day mean, measured in its 20-day swing -> kept: the graded size, from the close's distance above SMA20 in 20-day return standard deviations, as 1/(1+max(0,d)).
- Outcome: a larger rise over the next 5 days, upward -> kept: held 5 bars, long only.
- Verdict transfer: yes: a long position sized by unstretchedness, held only on heavy-volume rising days, rises more when its size is larger exactly as the idea claims, and fails to if the idea is false.
Forecast: The forecast is computed only on bars where the day's volume is above the mean of the prior 30 days' volume. The code also keeps it inside the rising regime. Everywhere else it is 0. On those bars it is the close's stretch above its 20-day simple mean, d = (close − SMA20) / SMA20 / s20, where s20 is the standard deviation of the last 20 daily returns. That stretch is turned into a proximity 1/(1+max(0,d)): it is 1 at or below the mean and shrinks smoothly as the close stretches higher. The proximity is then standardised against its past 60 values. The forecast is always positive (long only), largest when the rise is least stretched and smaller the more stretched it is.
Config: 127-02_heavy-volume-less-stretch-rises_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Take the bars at positions 0, 5, 10, ... of each window where the forecast is above 0. On each, compute the coin's 5-day return minus its mean 5-day return over all windows. Then take the OLS slope of that excess return on the forecast, with cases of the same day averaged into one, and read its t.
- Supporting check: The forecast-weighted mean of the same excess 5-day returns is above 0, so the position beats simply holding the coin.
- Confirm: The slope's t is 2 or more, the supporting check passes, and there are at least 100 cases.
- Reject: The slope's t is −2 or less, with at least 100 cases.
- Inconclusive: Any t between −2 and 2, a positive slope whose supporting check fails, or fewer than 100 non-overlapping cases.
