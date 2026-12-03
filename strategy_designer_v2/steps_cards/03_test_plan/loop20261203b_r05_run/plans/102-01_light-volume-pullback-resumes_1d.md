---
idea: 102-01_light-volume-pullback-resumes
brief: 102_rising-calm-quiet-pullback-resumes
data-instruments: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a coin has pulled back from its 10-day high -> kept: the regime line plus a pullback condition, with the 10-day high read by `DistanceFromHighComponent` (period 10).
- Comparison: mean daily volume of the pullback days, from the high to today, against the mean of the 10 advance days up to that high -> replaced: no component reads volume over windows anchored at the high's bar.
- Outcome: the coin rises over the next 5 days, more when the pullback volume is lighter -> kept: long only, a 5-bar horizon.
- Verdict transfer: no: fixed-window volume ratios would test a different quantity than volume since the high against the advance before it.
Reason: The comparison uses two volume windows that move with the date of the 10-day high: the pullback days after it, and the 10 days of advance ending on it. The catalogue's volume components (`VolumeRatioComponent`, `DownBarVolumeFadeComponent`, `DownStreakVolumeFadeComponent`, `UpDownMeanVolumeRatioComponent`) all use fixed windows or the current streak. No weighted mean, negative weight or regime of them can find the high's bar or set windows from it.
