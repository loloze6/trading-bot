---
idea: 134-01_absolute-shock-next-day-premium
brief: 134_two-sided-shock-next-day-premium
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the last day's move in absolute size, in units of the coin's 20-day standard deviation of daily returns -> adapted: the up-side and down-side scaled moves are standardised separately and summed, so each side is scaled by its own past mean.
- Comparison: the next-day rise against the coin's usual drift -> kept
- Outcome: the coin rises over the next day, more after larger shocks of either sign -> kept
- Verdict transfer: yes: the forecast is the shock size in swing units on every bar, and the test asks whether the next-day excess return grows with it.
Forecast: Two components, each over 1 bar against the standard deviation of the last 20 daily returns, today's included. The first is the day's rise in usual moves (`LargestScaledRiseInWindowComponent`, `period` 1, `vol_period` 20, `side` "up", `base` "std"). The second is the day's fall in usual moves (the same with `side` "down"). Each is standardised against its own last 60 values, with at least 20 needed, and the two have equal weight. On any bar only one side is non-zero, so the forecast is about |return| / s20 on the forecast scale. It is never negative, it is 0 only on a flat day, and it grows linearly with the shock's size whichever way the day went, up to the cap of 20. Each side is divided by its own past mean, so an up shock and a down shock of the same size can weigh slightly differently. The book is long only.
Config: 134-01_absolute-shock-next-day-premium_1d_config.json
Criterion:
- Horizon: 1 bar
- Main measure: On every bar of every coin and window, regress the next-day excess return on the bar's forecast. The next-day excess return is close[t+1] / close[t] - 1 minus the coin's mean daily return over all its windows. Report the slope's t, with the coin-days of the same calendar day summed together as one case.
- Supporting check: On bars whose forecast is in the top 20% of each coin's forecasts, compare the mean next-day excess return after up days and after down days. The mean after up days must not be negative with t ≤ -2, which would mean the large up days give back.
- Confirm: The slope is positive with t ≥ 2, and the supporting check passes.
- Reject: The slope is negative with t ≤ -2, or the slope confirms but large up days give back with t ≤ -2.
- Inconclusive: A slope t between -2 and 2 is inconclusive, as is a confirming slope whose up-day check cannot be read for lack of cases. At least 1000 independent days and at least 100 top-20% up-day cases are needed.
