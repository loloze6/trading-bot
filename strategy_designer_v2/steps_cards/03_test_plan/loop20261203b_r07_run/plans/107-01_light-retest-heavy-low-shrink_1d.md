---
idea: 107-01_light-retest-heavy-low-shrink
brief: 107_choppy-agitated-light-volume-retest
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: close back near the 30-day lowest low, that low made on heavy volume, retest on lighter volume, no close well below the low -> replaced: no component reads the volume of the bar that made the 30-day low, so "made on heavy volume" and "lighter than that day" cannot be measured.
- Comparison: retest-day volume smaller than the low-day's volume, the smaller the larger the rise -> replaced: catalogue volume ratios compare against window means, not against the low-making bar's volume.
- Outcome: price rises over the next 5 days -> kept: long-only, horizon 5 bars on daily bars.
- Verdict transfer: no: a test without the low-day volume would test proximity to a low on light volume, not the shrink from the flush to the retest.
Reason: The idea needs the volume of the specific bar that made the 30-day low, judged as heavy and set against the retest bar's volume. No catalogue component locates that bar and reads its volume, and no composition can. Weighted means of components cannot gate or multiply one reading by another, so the low-day volume cannot be rebuilt.
