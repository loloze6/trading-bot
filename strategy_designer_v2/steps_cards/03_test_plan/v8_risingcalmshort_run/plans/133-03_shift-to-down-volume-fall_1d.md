---
idea: 133-03_shift-to-down-volume-fall
brief: 133_rising-calm-down-volume-distribution
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, the coin's down-day share of volume over the past 5 days -> kept: the regime is added by code, and `DownDayVolumeShareComponent` (period 5) measures the share.
- Comparison: that share against the share over the 20 days before (bars t-24 to t-5) -> replaced: only the 25-day share including the last 5 days exists, and standardise scales each term against its own past.
- Outcome: the price falls over the next 2 days, more the larger the rise -> kept: a short over 2 bars, graded by the rise.
- Verdict transfer: no: the closest composition measures recent share minus a 25-day share, mixed with recent volume level, not the shift the idea names.
Reason: No component gives the down-day volume share of the last 5 bars minus that share over the 20 adjacent bars before them. The nearest combination is two `DownDayVolumeShareComponent`s (5 and 25 bars, weights 1 and -1). It differs from the idea's quantity in two ways. Its base overlaps the recent window, and the difference is weighted by the recent volume's weight (V20/V25), which is the level the idea excludes. Also, standardise divides each term by its own past mean, so the difference is not the shift. Other near components measure something else: `DownBarVolumeFadeComponent` is the mean down-bar volume, not a share, and `UpBarShareOfRiseComponent` with `long_period` counts bars, not volume.
