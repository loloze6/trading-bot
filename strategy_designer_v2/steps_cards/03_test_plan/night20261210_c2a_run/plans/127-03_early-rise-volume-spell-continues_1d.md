---
idea: 127-03_early-rise-volume-spell-continues
brief: 127_rising-volume-burst-depends-on-stretch
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising market, a 5-day spell on heavier volume than the prior 30-day average, the close still near its 20-day mean -> adapted: the heavy spell is a regime condition, and nearness is graded as the proximity above the 20-day SMA.
- Comparison: the spell's volume against the prior 30-day mean, and the stretch against the 20-day swing -> kept
- Outcome: a larger rise over the next 5 days, larger with heavier volume and a smaller stretch -> kept
- Verdict transfer: yes: the forecast exists only in rising bars after a heavier-than-usual 5-day spell, and it grows with volume and nearness, so a graded 5-day gain confirms or rejects the idea.
Forecast: The forecast is nonzero only in a rising market (the header's regime, added by code) and while the last 5 days' mean volume is above the mean of the 30 days before them (the log ratio is above 0). Inside that situation it is the equal-weight mean of two parts: - the log volume ratio (mean volume of t-4..t over the mean of t-34..t-5), standardised over 60 bars and clipped at 0, so it grows the heavier the spell; - the close's proximity to its 20-day SMA, 1/(1+max(0, distance in usual 20-day one-bar moves)), standardised over 60 bars, so it is largest at or below the mean and shrinks as the close stretches above it. Both parts are never negative, so the book is long only. Outside the situation the forecast is 0. Its size grows with the spell's volume and with how close the close sits to its mean.
Config: 127-03_early-rise-volume-spell-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope (t) of the coin's 5-bar forward return minus its mean 5-bar return over all windows, against the forecast. It is read on the non-overlapping 5-bar grid of each window, on the bars where the forecast is above 0.
- Supporting check: The mean excess 5-bar return (over the coin's mean 5-bar return) on grid bars with a forecast above 0 is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less.
- Inconclusive: A slope t between -2 and 2, or a t of 2 or more with the check failing. The test needs at least 100 grid cases with a forecast above 0; with fewer it is inconclusive.
