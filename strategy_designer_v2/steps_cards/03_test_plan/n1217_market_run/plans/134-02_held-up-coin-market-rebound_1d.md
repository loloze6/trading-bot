---
idea: 134-02_held-up-coin-market-rebound
brief: 134_market-wide-fall-next-day-rebound
data-instruments: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: b68eca8c56ec
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the market falls on the day while the coin falls less than the market or rises -> adapted: a regime condition (market's 1-day log move below 0 and the coin's move minus the market's at or above 0), and inside it the forecast is graded by the depth of the market's fall.
- Comparison: the market's fall against its usual daily swing over the past 30 days -> kept: standardise over 30 bars divides the market's daily move by its mean absolute daily move over the 30 prior days.
- Outcome: the coin rises over the next day, more after a deeper market fall -> kept: long for 1 bar, sized by that depth.
- Verdict transfer: yes: the test longs exactly the idea's situation, sized by the idea's measure, over its one-day horizon.
Forecast: The forecast is 0 on every bar except where two things hold: the market's log move over the day (`MarketMoveComponent`, period 1) is below 0, and the coin's log move minus the market's (`CoinAgainstMarketComponent`, period 1) is at or above 0. That condition is a regime rule. Inside the regime, the forecast is the market's daily move times 10, divided by the mean absolute market daily move of the 30 prior days, capped at 20 and negated. It is positive and long only there, since the market fell. It is about +10 for a fall of one usual daily move and grows linearly up to +20 at two usual moves or more.
Config: 134-02_held-up-coin-market-rebound_1d_config.json
Criterion:
- Horizon: 1 bars
- Main measure: The next-day return close[t+1]/close[t]-1 on the regime's bars (forecast > 0), minus the coin's mean daily return over all windows (holding). Cases on the same day are summed into one, and t is the mean over its standard error across days.
- Supporting check: On the same cases, the slope of that next-day excess return on the forecast is above 0 (the rise grows with the market's fall against its usual swing).
- Confirm: Mean next-day excess return above 0 with t >= 2, and the slope on the forecast above 0.
- Reject: Mean next-day excess return below 0 with t <= -2.
- Inconclusive: A t between -2 and 2, or a confirming t with a slope at or below 0. At least 100 distinct days with a case, over all coins and windows; fewer is inconclusive.
