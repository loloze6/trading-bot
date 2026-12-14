---
idea: 122-02_heavy-volume-multiday-rise-continues
brief: 122_rising-market-volume-confirmed-rise-continues
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising market, the coin has risen over the last 5 days, on heavy 5-day volume against its prior 30-day average -> adapted: the rising market is the header regime and the 5-day rise is a detector rule (close above its value 5 bars ago); inside both, the position is graded by the log of the 5-day mean volume over the prior 30-day mean, clipped at 0.
- Comparison: volume of the last 5 days against the coin's own average volume of the prior 30 days -> kept
- Outcome: the heavier that volume, the larger the rise over the next 5 days -> kept
- Verdict transfer: yes: the same situation, comparison and 5-day outcome are measured, and only the position size is graded by volume.
Forecast: The forecast is computed only on bars in the rising regime, which code adds, where the close is also above its close of 5 bars ago (the detector rule). On every other bar it is zero. Inside that situation one component sets the size. It is the log of the mean volume of the last 5 bars over the mean volume of the 30 bars before them (bars t-34 to t-5). This value is standardised over its own past 60 values (target 10) and clipped at 0, because the brief is long only. The forecast is 0 when the 5-day volume is at or below its prior average. It grows continuously as that volume rises further above the average, and is capped at +20.
Config: 122-02_heavy-volume-multiday-rise-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are the bars in the situation, sampled on a non-overlapping 5-bar grid per window. These are bars where `regime_trend` is rising, close[t] > close[t-5], and `vol5_vs_30` is recorded. For each case, compute the coin's 5-bar forward return minus the coin's mean 5-bar return over all windows. Then regress that excess return on the forecast and read the t of the slope.
- Supporting check: On the same grid, the mean excess 5-bar return of the cases with forecast > 0 is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes (mean excess return of the positive-forecast cases above 0).
- Reject: The slope's t is -2 or less, meaning heavier volume is followed by smaller 5-day rises.
- Inconclusive: A slope t between -2 and 2, or a slope t of 2 or more with the supporting check failing. The test needs at least 100 situation cases on the grid, including at least 30 with forecast > 0; below that it is inconclusive.
