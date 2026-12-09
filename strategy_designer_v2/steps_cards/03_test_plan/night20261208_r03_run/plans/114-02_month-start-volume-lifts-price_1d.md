---
idea: 114-02_month-start-volume-lifts-price
brief: 114_turn-of-month-scheduled-buying
data-instruments: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 7652453bfdb3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the close of the first day of a calendar month -> kept: a regime rule on the bar's day of month (1st), flat on every other bar.
- Comparison: that day's volume against the coin's same-weekday volume over the past 12 weeks -> kept: today's volume over the mean of the same weekday in the last 12 weeks, graded (the more the excess, the larger the long).
- Outcome: the price rises over the next 2 days, more with a larger excess -> kept: a long held 2 bars, judged by whether the 2-day excess return grows with the volume ratio.
- Verdict transfer: yes: the test measures exactly the first-day volume excess against the same 2-day rise the idea names.
Forecast: The forecast is zero on every bar except a bar stamped on the 1st of a month. On that bar it is today's volume divided by the mean volume of the same weekday over the prior 12 weeks. This ratio is scaled against its own past 85 values, so a usual ratio gives about +10. A signed power (exponent 2, pivot 10) then makes the forecast small when volume is at or below usual and large when it is well above usual. For example, a ratio of half the usual gives about +2.5 and 1.5 times the usual gives about +22.5. The forecast is always long and grows continuously with the excess.
Config: 114-02_month-start-volume-lifts-price_1d_config.json
Criterion:
- Horizon: 2 bars
- Main measure: On first-of-month bars, regress the coin's 2-bar forward return minus its mean 2-bar return over all windows (holding) on the bar's forecast. The result is the slope, with a t whose cases are summed per date across coins.
- Supporting check: Among the same cases, the mean excess 2-bar return of the top third of forecasts, minus that of the bottom third, is above 0.
- Confirm: The slope's t is at least +2 and the top-minus-bottom-third difference is above 0.
- Reject: The slope's t is at most -2.
- Inconclusive: Any slope t between -2 and +2, or a slope t of at least +2 with a top-minus-bottom difference at or below 0. At least 300 first-of-month cases spread over at least 60 distinct dates are needed; with fewer, the result is inconclusive.
