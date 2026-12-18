---
idea: 133-03_laggard-keeps-lagging-rising-leaders
brief: 133_laggard-follows-or-stays-behind
data-instruments: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: over the past 5 days the coins that rose most rose far more than this coin -> adapted: the regime is a leaders-minus-coin 5-day gap of at least 0.10 log with the leaders' move kept above zero (staircase of gap and coin-move steps), and the forecast is graded by the gap inside it.
- Comparison: the coin's return set against the market's average return -> kept: measured from the record's other-coin closes.
- Outcome: over the next 5 days the coin falls further below the market's average, more so the wider the gap -> kept: short the coin, graded by the gap, judged on its 5-day return minus the market's.
- Verdict transfer: yes: the measure reads the coin's lag behind the market after these exact situations, and its growth with the gap, so a confirm or a reject carries straight to the idea.
Forecast: The forecast is CoinBehindLeadersComponent with a period of 5. It is the leaders' average 5-day log move minus the coin's own, standardised over 60 bars and negated, so the book is short. It is non-zero only in the regime where the gap is at least 0.10 and the leaders rose. The regime has three condition sets. In each one the gap is at least k×0.10 and the coin's 5-day log move is at least −k×0.10, for k = 1, 2, 3. That guarantees the leaders' move (gap plus coin move) is at least 0. Inside the regime the short grows with the gap, up to the cap of 20. Outside it the forecast is 0.
Config: 133-03_laggard-keeps-lagging-rising-leaders_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Cases are grid bars (positions 0, 5, 10, … of each window) where the forecast is below 0. For each case, take the coin's 5-day return. Subtract the market's mean 5-day return over the coin and its other coins, read from the `other_close_<k>` columns. Then subtract the coin's own mean 5-day relative return over all its windows. The result is the case's lag. Report its mean, with a t computed with cases clustered by day.
- Supporting check: Across cases, the slope of the lag on the raw gap (`last_history_value` of `behind`) is below 0. A wider gap must mean a larger lag.
- Confirm: The mean lag is below 0 with t ≤ −2 over at least 30 cases, and the supporting check passes.
- Reject: The mean lag is above 0 with t ≥ +2 over at least 30 cases. That would mean the coin catches up with the market.
- Inconclusive: Any t between −2 and +2 is inconclusive. So is a confirming t whose slope is not below 0. Fewer than 30 cases, or cases falling on fewer than 20 distinct days, also gives no verdict.
