---
idea: 134-01_market-fall-day-rebounds-next
brief: 134_market-wide-fall-next-day-rebound
data-instruments: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b68eca8c56ec
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day on which the crypto market as a whole falls -> kept: the market's move over the bar (`market_return` feed), long only on its falling days.
- Comparison: the fall's depth against the market's usual daily swing over the past 30 days -> kept: the fall divided by the mean absolute market daily move of the 30 days before.
- Outcome: the coin rises over the next day, more for a deeper relative fall -> kept: next-bar coin return, judged against the coin's own mean daily return.
- Verdict transfer: yes: the forecast is the idea's scaled market fall on fall days and zero otherwise, held one day, so its next-day gains confirm or reject the idea directly.
Forecast: One component reads the market's log move over the day (`MarketMoveComponent`, period 1). `standardise` (window 30, min_periods 20) divides this bar's move by the mean absolute market move of the 30 days before it, times 10. That puts the move in units of the market's usual daily swing. `negate` turns a fall into a positive value, and `clip` at min 0 sets every up or flat market day to zero. The forecast is 0 when the market did not fall. On a fall day it is positive and grows linearly with the fall's depth in usual swings: a fall of one usual swing gives about +10, and the cap is +20. It never goes below 0, and it holds no regime.
Config: 134-01_market-fall-day-rebounds-next_1d_config.json
Criterion:
- Horizon: 1 bar
- Main measure: The forecast-weighted mean of the coin's excess next-day return, over every bar with forecast > 0. The excess return is close[t+1]/close[t]-1 minus the coin's mean daily return over all its windows. The measure is sum(forecast x excess) / sum(forecast). Its t is taken with the cases of one day summed together, so it is a day-clustered t.
- Supporting check: Among bars with forecast > 0, compare the top third by forecast with the bottom third by forecast. The mean excess next-day return of the top third, minus that of the bottom third, must be above 0.
- Confirm: The weighted mean excess return is above 0 with a day-clustered t of 2 or more, and the supporting check passes.
- Reject: The weighted mean excess return is below 0 with a day-clustered t of -2 or less.
- Inconclusive: Any t between -2 and 2 is inconclusive. A confirming t with a failed supporting check is also inconclusive. The test needs at least 100 distinct market-fall days with forecast > 0, across the coins and windows; with fewer, the result is inconclusive.
