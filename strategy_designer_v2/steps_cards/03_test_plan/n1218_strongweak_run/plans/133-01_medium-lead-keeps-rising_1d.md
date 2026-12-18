---
idea: 133-01_medium-lead-keeps-rising
brief: 133_relative-strength-carry-or-fade
data-instruments: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's 14-day return has run above the other coins' average 14-day return -> kept: CoinAgainstMarketComponent over 14 bars. Including the coin itself in the average only scales the lead by (N−1)/N, which standardise removes.
- Comparison: the average 14-day return of the other coins in its market (the brief's 12 coins) -> kept
- Outcome: the coin keeps rising over the next 14 days, more for a wider lead -> kept: long held 14 bars, sized by the lead
- Verdict transfer: yes: the forecast is the idea's own lead, sized by its width, and is judged on the coin's next 14-day rise net of its normal drift.
Forecast: The forecast uses one indicator, CoinAgainstMarketComponent with period 14. It is the coin's 14-day log move minus the summed average log move of the run's coins over the same 14 bars. It is standardised against its own past 60 values, so a usual-sized lead gives about 10. It is then clipped at 0. The forecast is positive and grows linearly with the width of the coin's lead over the others. It is zero whenever the coin is level with or behind them, because the idea speaks only of leaders. It is capped at 20.
Config: 133-01_medium-lead-keeps-rising_1d_config.json
Criterion:
- Horizon: 14 bars
- Main measure: On each window's non-overlapping 14-bar grid, take the cells with forecast > 0. For each cell, compute the coin's return over the next 14 bars minus the coin's normal 14-bar drift (its mean over all windows, i.e. holding). Then take the forecast-weighted mean of these excess returns. Its t is computed with cells of the same date summed together.
- Supporting check: Over the same cells, the least-squares slope of excess return on forecast is above 0.
- Confirm: The forecast-weighted mean excess return is > 0 with t ≥ 2, and the slope is > 0.
- Reject: The forecast-weighted mean excess return is < 0 with t ≤ −2.
- Inconclusive: Any t between −2 and 2 is inconclusive. So is a confirming main measure with a slope ≤ 0. The test needs at least 100 grid cells with forecast > 0, on at least 50 distinct dates; fewer is inconclusive.
