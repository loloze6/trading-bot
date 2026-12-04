---
idea: 107-02_climax-volume-quick-normalisation
brief: 107_falling-agitated-climax-volume-fade
data-instruments: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: falling agitated market; a recent day's volume far above its 20-day average; the price has since stayed above that day's low -> replaced: no catalogue component finds the climax day, its volume multiple or its low, so nothing anchors the situation on it.
- Comparison: the fewer days volume took to fall back to its 20-day average after the climax, the larger the rise -> replaced: no component counts the days from the climax to volume's return to its average.
- Outcome: the coin rises over the next 5 days -> kept: a long forecast held 5 bars on daily bars.
- Verdict transfer: no: without the climax day, its low and the fade's speed, a test would measure some other volume reading, not this idea.
Reason: The idea needs only one coin's own volume, lows and closes. The config could hold it as a regime condition (a recent climax with its low intact) plus a graded forecast (the speed of the fade). No catalogue component, alone or combined, locates the climax bar. `VolumeRatioComponent` reads only the latest bars. `DownStreakVolumeFadeComponent` and `PullbackToAdvanceVolumeFadeComponent` anchor on a close streak or a price high, not a volume climax. No component tracks the climax bar's low or counts the days until volume reverts.
