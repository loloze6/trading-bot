---
idea: 107-01_climax-volume-fade-rebound
brief: 107_falling-agitated-climax-volume-fade
data-instruments: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling agitated market, a day within the last five whose volume stood far above its 20-day average, with no close since below that day's low -> replaced: no catalogue component finds such a day or checks its low, so any build would measure something else.
- Comparison: the climax day's volume against the mean volume of the days after it -> replaced: no component anchors a volume fade on the climax day (PullbackToAdvanceVolumeFade anchors on the price high, DownStreakVolumeFade on the current down streak).
- Outcome: the coin rises over the next 5 days, more for a faster fade -> kept: a graded long forecast held 5 bars.
- Verdict transfer: no: a test built from a substitute anchor or a lagged volume ratio would neither confirm nor reject a fade measured from the climax day with its low intact.
Reason: The idea needs only the coin's own volume, closes and lows, and the config could hold it: a graded component inside the falling agitated regime. But no component finds the highest-volume day of the last five against its 20-day average, tests that no later close went under its low, or sets its volume against the mean volume since. VolumeRatioComponent always puts bar t in the numerator, and rules and vetoes cannot say "within the last five days", so no combination builds it.
