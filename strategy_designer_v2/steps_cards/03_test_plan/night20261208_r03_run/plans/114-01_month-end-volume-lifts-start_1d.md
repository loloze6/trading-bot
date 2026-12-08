---
idea: 114-01_month-end-volume-lifts-start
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
- Situation: the close of a calendar month's last day, with that day's volume above its same-weekday 12-week usual -> kept: a regime rule selects the month's last daily bar, and a veto keeps only the bars whose volume is above usual.
- Comparison: that day's volume against the coin's mean volume on the same weekday over the past 12 weeks -> kept: the volume is divided by the mean of the 12 prior same-weekday volumes, and the more it exceeds that mean, the larger the long.
- Outcome: the price rises over the next 3 days, more for heavier volume -> kept: each bet is held 3 daily bars.
- Verdict transfer: yes: the test bets only on month-end days with heavier-than-usual volume, sized by the excess, and measures the 3-day rise that follows.
Forecast: The regime detector selects only the month's last daily bar, where `DaysToMonthEndComponent` reads 0. A veto sends that bar to a flat slot when the same-weekday volume ratio is below 1, the ratio being `SameWeekdayVolumeRatioComponent` (12 weeks, step 7). Inside the regime the forecast is the mean, at equal weights, of two parts. The first is the same-weekday volume ratio, standardised against its own last 60 daily values (about 10 at usual volume, larger when heavier). The second is the constant -10. The forecast is about 5 x (ratio / its usual level - 1): near 0 when the day's volume is just at its usual level, and growing as the volume exceeds it, up to about +5 at twice usual. On every other bar the forecast is 0, and each bet is held for the 3-day horizon.
Config: 114-01_month-end-volume-lifts-start_1d_config.json
Criterion:
- Horizon: 3 bars
- Main measure: Per case, the coin's 3-bar return from the case bar's close minus the coin's normal 3-bar drift. A case is a month-end bar where the forecast rose by at least the band. The drift is the mean over non-overlapping 3-bar stretches of all its windows. The measure is the mean of this excess over the cases, with a t that sums the cases of one day together.
- Supporting check: Split the cases at the median forecast. The mean excess 3-bar return of the upper half minus that of the lower half is above 0.
- Confirm: The mean excess 3-bar return is above 0 with t >= 2, and the upper-half minus lower-half difference is above 0.
- Reject: The mean excess 3-bar return is below 0 with t <= -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a confirming t whose upper-minus-lower difference is 0 or below. At least 100 cases on at least 30 distinct days are needed, else inconclusive.
