---
idea: 134-02_wide-daily-range-falls
brief: 134_rising-calm-wide-swing-coins-fall
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR
data-bar: 1d
data-period: folds A, B, C, D
outcome: untestable
catalogue: d87eb19406af
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a coin's average 20-day high-to-low range as a share of its close -> replaced: no catalogue component outputs this mean relative range; the nearest, MeanAbsReturnComponent, gives close-to-close moves, and `standardise` turns any level into a ratio to the coin's own past.
- Comparison: the large-swing coin against quieter coins in the same calm uptrends -> replaced: one coin is read at a time, so only the coin against its own past can be measured, which the brief calls a separate theory.
- Outcome: the price falls over the next 14 days, more the larger the swing -> kept: a short held 14 bars on daily bars, sized by the swing.
- Verdict transfer: no: the test would grade a coin's swing against its own history, not against other coins, so neither result would bear on the idea.
Reason: The idea ranks coins against each other ("the fragile one among calm uptrends"; larger-swing coins fall more than quieter ones), and the config sees only one coin's bars. The mandatory `standardise` step also rescales a coin's swing by its own past values, which is the separate theory the brief excludes.
