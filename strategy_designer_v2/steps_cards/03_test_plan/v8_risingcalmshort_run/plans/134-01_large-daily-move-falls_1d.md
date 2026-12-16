---
idea: 134-01_large-daily-move-falls
brief: 134_rising-calm-wide-swing-coins-fall
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR
data-bar: 1d
data-period: folds A, B, C, D
outcome: untestable
catalogue: d87eb19406af
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rising calm market, and a coin's mean absolute daily close-to-close move over the past 20 days -> kept: the code adds the regime, and `MeanAbsReturnComponent` (period 1, window 20) measures the move.
- Comparison: a larger usual move against quieter coins, by its absolute level -> replaced: the mandatory `standardise` grades the move against the coin's own past, which is the widening the brief excludes.
- Outcome: the price falls over the next 10 days, more the larger the move -> kept: a short held 10 bars on daily bars.
- Verdict transfer: no: the test would measure a coin's swing against its own past, not its level against quieter coins, so neither result would speak to the idea.
Reason: The idea compares a coin's swing level with other coins' levels, and that needs the other coins' data, which the config does not see. The guide's hard rule also makes `standardise` the first transform of every component, and it divides any measure by the coin's own past values. A forecast graded by the absolute, cross-coin level of the move therefore cannot be expressed.
