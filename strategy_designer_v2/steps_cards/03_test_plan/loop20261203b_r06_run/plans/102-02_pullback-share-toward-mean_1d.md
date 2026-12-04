---
idea: 102-02_pullback-share-toward-mean
brief: 102_rising-agitated-average-pullback-bounce
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: bc8ac7ebb814
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, agitated market, the share of the gap between the 20-day high and the 200-day mean that the close has given back -> kept: the regime comes from the header, and inside it the share is measured as stated and graded.
- Comparison: none (a graded relation: a larger share goes with a larger rise) -> kept
- Outcome: the coin rises more over the next 5 days -> kept: held 5 bars and judged against holding the coin.
- Verdict transfer: yes: the forecast is the share itself, inside the idea's regime, so a slope of the 5-day excess return on it answers the idea either way.
Forecast: The forecast uses `LowToAverageClosedShareComponent` with the 20-day highest close, the 200-day SMA, `extreme` "high", `source` "close" and `cap` "none". Its value is (20-day closing high − close) / (20-day closing high − SMA200), the share of the gap already given back. It is 0 at the high, grows linearly as the close falls toward the average, and is 1 at the average. It is standardised against its own past 200 values. It is never negative, so the book is long only: flat at a fresh high, and larger the deeper the pullback toward the average. The step-3 code adds the regime vetoes, so the book holds nothing outside rising agitated bars.
Config: 102-02_pullback-share-toward-mean_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use bars where `regime_trend` is rising and `regime_agitation` is agitated, on a non-overlapping 5-bar grid per window. Pool all coins and regress each case's 5-day return, minus that coin's mean 5-day return over all windows, on the forecast at the case's bar. Report the slope's t.
- Supporting check: Among cases with a positive forecast, the mean excess 5-day return of the top third of forecasts minus that of the bottom third must be above 0.
- Confirm: The slope t is ≥ 2 and the supporting check passes, with at least 30 grid cases.
- Reject: The slope t is ≤ −2, meaning deeper pullbacks toward the average are followed by weaker 5-day returns than holding. This is the brief's stated falsifier.
- Inconclusive: A slope t between −2 and 2, or a t ≥ 2 whose supporting check fails, is inconclusive. Fewer than 30 grid cases inside the regime is also inconclusive, whatever the t.
