---
idea: 133-02_cheap-leverage-fall-rebounds
brief: 133_leverage-cost-decides-fall-continuation
data-instruments: BCH, ATOM, ZEC, LDO, FIL, DOGE, GRT, CRV, TRX, ETH, XMR, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the 30-day dollar margin rate on Bitfinex is low against its past 90 days, and the coin has fallen over the last 3 days -> kept
- Comparison: the rate against its own past 90 days -> kept
- Outcome: the coin rises back over the next 5 days, more after a lower rate and a deeper fall -> adapted: the 5-day rise is held for 5 bars, with a position graded by the rate's lowness and the fall's depth.
- Verdict transfer: yes
Forecast: The forecast exists only when both parts of the idea's situation hold at the bar's close. It is flat on every other bar. The two conditions are set in the regime detector: - Rate condition. A veto sends the bar to a flat slot when the Bitfinex rate (`LendingRateLevelComponent`, `period` 1) is at or above its 90-day mean. The veto tests the rate after `standardise` (`window` 90): 10 × rate / mean of the past 90 rates, which must stay below 10. - Fall condition. A rule selects `mean_reversion` only when the 3-bar return (`PriceEvolutionOnPeriodComponent`, `comparison_period` 3) is below 0. Inside the regime, the forecast is the weighted mean of three parts: - Fall depth, weight 2. The 3-bar return after `standardise` (60/20), then `negate`. It is positive on a fall and grows with the depth. - Rate lowness, weight 1. The rate after `standardise` (90/30), then `negate`. This gives −10 × rate / mean90. - Offset, weight 1. A `BuyAndHoldStrategy` constant of +10. With the rate part it gives 10 − 10 × rate / mean90. That is 0 when the rate equals its 90-day mean and grows as the rate falls further below it. Inside the regime both parts are positive, so the forecast is long only. It is near 0 at the edges of the situation: a rate just under its mean together with a tiny fall. It grows with a lower rate and with a deeper fall.
Config: 133-02_cheap-leverage-fall-rebounds_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The cases are the bets, each a rise of the forecast of at least 2 points, read once per 5-bar grid cell of each window. For each case, take the coin's 5-bar return from the signal bar's close, minus the coin's mean 5-bar return over all windows. Report the mean of these values and its t, with cases on the same day taken together.
- Supporting check: The mean excess 5-bar return of cases in the upper half of the forecast is above that of cases in the lower half (difference greater than 0).
- Confirm: The mean excess 5-bar return is positive with t ≥ 2 over at least 30 cases, and the supporting check passes.
- Reject: The mean excess 5-bar return is negative with t ≤ −2 over at least 30 cases.
- Inconclusive: Any t between −2 and 2. A confirming t whose supporting check fails. Fewer than 30 cases, whatever the t.
