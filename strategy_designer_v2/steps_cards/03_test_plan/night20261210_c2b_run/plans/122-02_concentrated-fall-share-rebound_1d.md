---
idea: 122-02_concentrated-fall-share-rebound
brief: 122_young-sharp-fall-rebound-only
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 783ef515fd2a
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, the share of the current leg down that came in the last 3 days -> kept: the regime line, with LegRecentFallShareComponent (recent 3) grading the share
- Comparison: none -> kept
- Outcome: the coin rises over the next 5 days, more as the share grows -> kept: long only, held 5 bars
- Verdict transfer: yes: the forecast is the idea's own share inside the idea's regime, and the test judges its 5-day rise against the coin's drift.
Forecast: On daily bars the forecast uses one indicator, LegRecentFallShareComponent with period 60 and recent 3. Its leg is the fall from the highest close of the last 60 days. Its value is the share of that fall that came in the last 3 days, from 0 to 1. It is standardised over its past 60 values (min_periods 20), so a typical share gives about +10 and the forecast is capped at 20. It is clipped at 0, so it stays long only. The forecast is 0 at the window's high and 0 when the last 3 days did not fall. It grows in proportion to the share. The regime code keeps it flat outside falling agitated bars.
Config: 122-02_concentrated-fall-share-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use regime bars on the non-overlapping 5-bar grid of each window. For each case, take the coin's 5-day return minus its mean 5-day return over all windows. Regress that excess return on the forecast and read the slope's t.
- Supporting check: On the days of the regime, the book's Sharpe minus holding's Sharpe, before costs, is above 0.
- Confirm: The slope is positive with t ≥ 2, and the supporting check passes.
- Reject: The slope is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or a confirming slope with a failed supporting check. The test needs at least 100 grid cases with a forecast above 0; with fewer, the result is inconclusive whatever the t.
