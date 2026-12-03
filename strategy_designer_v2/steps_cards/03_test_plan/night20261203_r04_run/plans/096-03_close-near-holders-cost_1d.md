---
idea: 096-03_close-near-holders-cost
brief: 096_calm-downtrend-average-retest-fades
data-instruments: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: close below its 200-day volume-weighted average price, in a falling calm market -> replaced: no catalogue component computes a 200-day VWAP; an SMA or EMA would be a different average.
- Comparison: the closer below the VWAP, the more it falls -> adapted: graded by nearness to the VWAP from below, zero at or above it.
- Outcome: the coin falls over the next 5 days -> kept: short, 5 bars on daily bars.
- Verdict transfer: no: a test on a plain moving average would judge a different cost basis, not the volume-weighted price the idea names.
Reason: The idea needs the coin's 200-day volume-weighted average price, which can be computed from its own close and volume columns. No component in the catalogue computes a VWAP. Moving averages are SMA or EMA only, and no composition weights closes by volume over a window.
