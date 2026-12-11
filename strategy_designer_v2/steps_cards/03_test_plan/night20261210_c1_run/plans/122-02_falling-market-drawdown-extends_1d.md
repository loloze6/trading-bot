---
idea: 122-02_falling-market-drawdown-extends
brief: 122_falling-market-weakness-keeps-falling
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, the close's distance below its highest close of the past 60 days -> kept
- Comparison: the further below the high, the larger the fall -> kept
- Outcome: the coin falls over the next 20 days, more so the deeper it sits below the high -> kept
- Verdict transfer: yes: the forecast is the idea's distance below the 60-day closing high, held short for 20 days, only in the falling regime.
Forecast: The forecast uses one indicator, the close's percent distance below its highest close of the last 60 daily bars, bar t included. This value is 0 at a new high and grows more negative the deeper the close sits below it. It is standardised over its own past 60 values, so its average depth gives about -10 and it is capped at -20. A clip at 0 keeps it short only. The forecast is 0 at the 60-day high and grows linearly into a larger short as the distance deepens. The falling regime is added by code, so outside it the book is flat.
Config: 122-02_falling-market-drawdown-extends_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: Use the falling-regime bars on a non-overlapping 20-bar grid per window. At each, take the coin's 20-day forward return minus its mean 20-day return over all windows, and regress it on the forecast (post_pipeline_value, at most 0). The measure is the slope's t, with cases of one day pooled.
- Supporting check: On grid cases with forecast at or below -10, the mean 20-day excess return is below zero.
- Confirm: The slope is positive with t ≥ 2: deeper below the high (a more negative forecast) is followed by lower excess returns. The supporting check also passes.
- Reject: The slope is negative with t ≤ -2: deeper below the high is followed by higher excess returns, a rebound.
- Inconclusive: Any slope with |t| < 2, or a confirming slope whose supporting check fails. At least 30 grid cases in the falling regime, spread over at least 10 windows, are needed; with fewer it is inconclusive.
