---
idea: 114-01_month-end-volume-lifts-start
brief: 114_turn-of-month-scheduled-buying
data-instruments: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the close of a calendar month's last day -> replaced: no catalogue component reads the day of the month, so a config could only use some other quantity.
- Comparison: that day's volume against the coin's mean volume on the same weekday over the past 12 weeks -> replaced: `VolumeRatioComponent` averages all recent days, not only the same weekday.
- Outcome: the price rises over the next 3 days, more the heavier the volume -> kept: a 3-bar holding period on daily bars with a graded long forecast.
- Verdict transfer: no: the test cannot find the month's last day or the same-weekday volume, so its result would not judge this idea.
Reason: The month's last day and a same-weekday volume baseline both come from the coin's own bars (`timestamp`, `volume`), and the config could hold them as a regime rule and a graded component. But no catalogue component computes either one, alone or combined. `WeekdayComponent` gives only the weekday, and every volume component averages consecutive bars.
