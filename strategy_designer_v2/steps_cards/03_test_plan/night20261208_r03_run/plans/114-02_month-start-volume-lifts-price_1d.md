---
idea: 114-02_month-start-volume-lifts-price
brief: 114_turn-of-month-scheduled-buying
data-instruments: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the close of the first day of a calendar month -> replaced: no catalogue component reads the day of the month, only the weekday or the hour.
- Comparison: that day's volume against the coin's usual volume for the same weekday over the past 12 weeks -> replaced: `VolumeRatioComponent` compares with consecutive past bars, not with the same weekday.
- Outcome: the price rises over the next 2 days, more the heavier the day -> kept: the 2-bar return on 1d bars, held 2 bars.
- Verdict transfer: no: without the month's first day and the same-weekday volume base, the test would measure another situation and another comparison.
Reason: The day of the month and the same-weekday volume base are both in the coin's own bars (`timestamp`, `volume`), and the config could hold them: a regime rule selecting day 1, and a graded volume ratio inside it. No catalogue component computes either one. `WeekdayComponent`, `HourOfDayComponent` and `HoursToSettlementComponent` read only the weekday or the hour. `VolumeRatioComponent` and the other volume components average consecutive bars, and no composition of them isolates every seventh bar.
