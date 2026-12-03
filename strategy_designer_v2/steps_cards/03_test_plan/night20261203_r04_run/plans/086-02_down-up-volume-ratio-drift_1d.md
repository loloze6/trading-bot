---
idea: 086-02_down-up-volume-ratio-drift
brief: 086_calm-downtrend-down-volume-skew-continues
data-instruments: XRP, DOT, XMR, INJ, FIL, DOGE, BTC, TRX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, calm market, the 20-day average volume per down day exceeds that per up day -> adapted: the regime falling calm is added by code; inside it, the down/up mean-volume skew (log) over 20 days is graded and is zero when down days are not heavier.
- Comparison: down-day average volume against up-day average volume, over the last 20 days -> kept
- Outcome: the coin falls further over the next 5 days, more with a larger skew -> kept
- Verdict transfer: yes: the test measures this skew in this regime against the coin's 5-day moves, so a confirm or a reject carries over to the idea.
Forecast: One component, DownUpVolumeSkewComponent (period 20, form "log"). It is ln of the mean volume on down-close days over the mean volume on up-close days in the last 20 bars. It is standardised over 60 past values (min_periods 20), so a usual skew reads about 10. It is then clipped at 0 and negated. The forecast is negative (short) when down days traded heavier than up days, and the short grows with the skew up to -20. It is 0 when up days are as heavy or heavier, so it never goes long. The book is flat outside falling calm, which the code adds.
Config: 086-02_down-up-volume-ratio-drift_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: On each window's non-overlapping 5-bar grid, take the in-regime cells with forecast < 0. For each, take the coin's 5-bar forward return minus the coin's normal 5-bar drift (its mean over all windows). Take the mean of these excess returns weighted by |forecast|, with its t (one day's cases summed together).
- Supporting check: Among in-regime grid cells, the mean excess 5-bar return of cells with forecast < 0, minus that of cells with forecast = 0 (balanced or up-heavy volume), is below 0.
- Confirm: The weighted mean excess return is negative with t ≤ -2, and the supporting difference is below 0.
- Reject: The weighted mean excess return is positive with t ≥ +2: heavy down-day volume is followed by stronger moves than drift.
- Inconclusive: Any t between -2 and +2, or a confirm-level main measure whose supporting difference is not below 0. A test with fewer than 30 short cases on distinct days is also inconclusive.
