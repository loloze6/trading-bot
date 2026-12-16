---
idea: 133-02_down-day-volume-weight-fall
brief: 133_rising-calm-down-volume-distribution
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: rising calm market, down-day mean volume heavier than up-day mean volume over the past 10 days -> kept
- Comparison: average volume on down days against average volume on up days, 10 days -> kept
- Outcome: the heavier that skew, the more the price falls over the next 3 days -> kept
- Verdict transfer: yes: the forecast is the idea's own 10-day down/up volume skew, shorted more as it grows, held 3 days inside the regime.
Forecast: The forecast uses one indicator, `DownUpVolumeSkewComponent` with a 10-bar period and form "log". Its value is ln(mean volume on down-close days / mean volume on up-close days) over the last 10 daily bars. It is standardised over its own past 60 values (min_periods 20), then negated and clipped at a maximum of 0 so the strategy stays short only. The forecast is negative when down days traded heavier than up days. It grows in size as that skew grows, up to -20. It is zero when up days trade as heavy or heavier. The regime (rising calm) is added by code, so the book is flat outside it.
Config: 133-02_down-day-volume-weight-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Use the non-overlapping 3-bar grid of each window, on in-regime bars with forecast < 0. For each case, take the coin's 3-bar forward return minus its mean 3-bar return over all its windows (holding the coin), with the sign flipped for a short. Average these excess returns weighted by |forecast|. The t is computed with the cases of one day summed together.
- Supporting check: none
- Confirm: The weighted mean short-side excess return is above 0 with a t of 2 or more: heavier down-day volume is followed by falls beyond the coin's drift, growing with position size.
- Reject: The weighted mean short-side excess return is below 0 with a t of -2 or less: heavier down-day volume is followed by rises beyond drift.
- Inconclusive: Any t between -2 and +2, or fewer than 100 independent cases (grid cells with forecast < 0 in the regime, across all coins and windows).
