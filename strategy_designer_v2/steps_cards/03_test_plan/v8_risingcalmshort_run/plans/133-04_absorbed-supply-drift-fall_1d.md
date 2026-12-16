---
idea: 133-04_absorbed-supply-drift-fall
brief: 133_rising-calm-down-volume-distribution
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: rising calm market, 10-day return still up, a large share of that period's volume on down days -> adapted: the regime and "10-day return up" are regime conditions; the down-day volume share over those 10 days grades the size of the position.
- Comparison: the 10-day return judged against zero (still up) -> kept
- Outcome: price falls over the next 3 days, more as the share grows -> kept
- Verdict transfer: yes: the test shorts in that situation, sized by the 10-day down-day volume share, and judges the 3-day fall beyond the coin's drift against that size.
Forecast: The code's veto keeps the book flat outside a rising calm regime. Inside it, the detector sends a bar to `trending` only when the 10-day close-to-close return (PriceEvolutionOnPeriodComponent, 10) is above 0. Every other bar goes to `unknown`, which is null and so flat. On `trending` bars the forecast is the share of the last 10 days' volume traded on down closes (DownDayVolumeShareComponent, period 10, "share"). That share is standardised against its own past 60 values (target 10, cap 20) and then negated. The forecast is therefore always zero or below, so the book is short only. The short grows in proportion to the down-day volume share: a share at its usual size gives about -10, and twice its usual size reaches the -20 cap. It is zero only when no volume fell on down days.
Config: 133-04_absorbed-supply-drift-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Use the non-overlapping 3-bar grid of each window and keep the bars with a forecast below 0. On those bars, regress the coin's 3-bar forward return minus its mean 3-bar return over all its windows (holding the coin) on abs(forecast). The measure is the slope's t, with independent cases counted as grid bars and the cases of one day grouped.
- Supporting check: On the same cases, take the top third by abs(forecast). Their mean excess 3-bar return must be below 0.
- Confirm: The slope has t ≤ -2, so a larger down-day volume share comes before a larger fall beyond drift. The supporting check must also pass.
- Reject: The slope has t ≥ +2, so a larger down-day share comes before larger rises beyond drift.
- Inconclusive: Any t between -2 and +2, or a confirming slope whose top-third mean is not below 0. The test also needs at least 100 independent active cases across at least 6 coins; with fewer it is inconclusive.
