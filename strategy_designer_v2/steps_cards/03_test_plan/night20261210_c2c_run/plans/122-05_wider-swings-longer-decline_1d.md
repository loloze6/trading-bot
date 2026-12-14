---
idea: 122-05_wider-swings-longer-decline
brief: 122_falling-agitated-decline-spreads-over-week
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a coin's daily swings over the last 20 days -> kept: the regime is the code's `falling agitated`, and the swings are the 20-day standard deviation of daily returns.
- Comparison: wider swings against narrower swings -> kept: the short grows with the swings' size against their own past.
- Outcome: the coin falls more over the next 7 days -> kept: 7-bar forward return, short side.
- Verdict transfer: yes: the test measures inside the regime whether larger swings are followed by larger 7-day falls, so a confirm or a reject carries to the idea.
Forecast: One component, `VolatilityFromStdDevComponent` with vol_period 21. It is the standard deviation of the last 20 daily returns, in percent, and it is never negative. It is standardised over its own past 60 values (min_periods 20), which puts it near 10 when the swings are at their usual size and up to 20 when they are wider. It is then negated. Inside the regime the forecast is therefore always short (negative). Its size grows continuously with how wide the last 20 days' swings are against their recent usual level. It is never positive, which keeps the brief's short-only side. Outside the falling agitated regime the code's regime keeps it at 0.
Config: 122-05_wider-swings-longer-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: Sample the bars with a non-zero forecast on a 7-bar grid in each window. For each case, take the coin's 7-bar forward return minus the coin's mean 7-bar return over all its windows (holding the coin). Regress that excess return on the forecast's absolute value, and take the slope's t.
- Supporting check: On the same cases, the mean excess 7-bar return weighted by the forecast's absolute value is below 0, so the short beats holding the coin before costs.
- Confirm: The slope is negative with t ≤ -2 (wider swings are followed by larger falls than holding), and the supporting check passes.
- Reject: The slope is positive with t ≥ +2 (wider swings are followed by smaller falls or by rises).
- Inconclusive: Any slope with |t| < 2, or a negative slope with t ≤ -2 whose weighted mean excess return is not below 0. A test with fewer than 30 independent grid cases in the regime, over all coins and windows, is also inconclusive.
