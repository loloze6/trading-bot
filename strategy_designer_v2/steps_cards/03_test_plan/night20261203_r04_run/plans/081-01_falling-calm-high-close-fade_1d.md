---
idea: 081-01_falling-calm-high-close-fade
brief: 081_calm-downtrend-high-close-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d3495faf5f30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, calm market, a day closes in the upper half of its own range -> kept: the regime line keeps the falling calm market, and the forecast is zero unless the close is above the day's mid-range.
- Comparison: the fall is larger the nearer the close sits to the day's high -> kept: the short grows linearly with the close's position from mid-range up to the high.
- Outcome: the price falls over the next day -> kept: each bet is held 1 daily bar and judged on the next day's return against the coin's drift.
- Verdict transfer: yes: the forecast is exactly the upper-half close location, short-only, inside the named regime, judged on the next day's move.
Forecast: The forecast uses one component: the day's close position within its own high-low range, DonchianBreakoutComponent with period 1, source high_low and form position. It reads -sf at the low, 0 at mid-range and +sf at the high. It is standardised against its own past 60 values, clipped at 0 so every close in the lower half gives zero, then negated. The result is short only. It is zero when the close is at or below the day's mid-range, grows continuously as the close nears the high, and is largest when the close is at the high. The step 3 code adds the falling calm regime, so the forecast is flat on every bar outside that regime.
Config: 081-01_falling-calm-high-close-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: Take the bars with a forecast below 0. On each, take the coin's next-day return (close[t+1]/close[t]-1) minus the coin's mean daily return over all its windows, signed in the short direction. The measure is the mean of this excess, with its t taken with the cases of one day summed together.
- Supporting check: Split the short cases at the median of |forecast|. The mean short-direction excess of the upper half minus that of the lower half must be above 0 (Welch t > 0).
- Confirm: The idea is confirmed when the main mean excess is above 0 with t ≥ 2 and the supporting check passes.
- Reject: The idea is rejected when the main mean excess is below 0 with t ≤ -2, meaning high closes in this regime are followed by a next day that is stronger than drift.
- Inconclusive: Any main t between -2 and +2 is inconclusive, as is a main t ≥ 2 when the near-high half does not fall more than the near-mid half. At least 30 distinct days with short cases are needed; with fewer, the result is inconclusive.
