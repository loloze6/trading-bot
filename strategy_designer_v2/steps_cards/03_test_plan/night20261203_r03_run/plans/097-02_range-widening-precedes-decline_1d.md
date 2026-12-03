---
idea: 097-02_range-widening-precedes-decline
brief: 097_rising-calm-swing-widening-decline
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, the coin's 10-day average daily range (high minus low against the close) has widened -> replaced: the catalogue's only ratio of short to long mean bar range (`MeanBarRangeRatioComponent`) uses absolute high minus low, not range against the close.
- Comparison: against its 90-day average daily range, by how far it has widened -> replaced: same component, absolute ranges, so a 90-day uptrend's price rise inflates the measured widening.
- Outcome: the coin falls over the next 5 days, more as the widening grows -> kept: a graded short held 5 bars, judged against the coin's drift.
- Verdict transfer: no: a test on absolute-range ratios in a rising market measures price growth together with range widening, so neither its confirm nor its reject is the idea's.
Reason: The idea's measure is a ratio of mean relative daily ranges, (high − low) / close, over 10 days against 90 days. No catalogue component computes it. `MeanBarRangeRatioComponent` and `RangeCompressionRatioComponent` use absolute ranges, and no transform can divide each bar's range by its own close before averaging. Return-std volatility ratios measure a different quantity.
