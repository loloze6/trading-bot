---
idea: 102-02_thinning-pullback-volume-rebound
brief: 102_rising-calm-quiet-pullback-resumes
data-instruments: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, the coin has pulled back from its 10-day high -> kept: the header regime plus a condition that the close is below its 10-day high (`BarsSinceHighComponent` or `DistanceFromHighComponent`, period 10).
- Comparison: how fast daily volume has shrunk from day to day since that high -> replaced: the catalogue's nearest measure is the volume fade over the current run of down closes (`DownStreakVolumeFadeComponent`), not over the bars since the high.
- Outcome: a larger rise over the next 5 days -> kept: a long, graded forecast held 5 bars on daily bars.
- Verdict transfer: no: the down-run fade drops every pullback that has an up day in it and reads 0 there, so its verdict is about down runs, not pullbacks since the high.
Reason: The idea measures how fast volume shrinks over the bars since the 10-day high. No component anchors a volume trend to the bar of the last high. The volume-fade components use the current down-close run or fixed windows, so building it from them would replace the idea's measure.
