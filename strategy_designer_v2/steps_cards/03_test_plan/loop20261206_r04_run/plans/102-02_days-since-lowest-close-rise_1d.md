---
idea: 102-02_days-since-lowest-close-rise
brief: 102_falling-agitated-held-low-time-rises
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: falling agitated market; days since the close was last its 30-day lowest close -> adapted: the regime comes from the header; the days are counted as bars since the lowest of the last 30 closes, capped at 29.
- Comparison: more days against fewer days -> kept: the forecast grows with the days since the low.
- Outcome: price rises over the next 5 days -> kept: the 5-bar forward return, long only.
- Verdict transfer: yes: the forecast grows only with the days since the closing low, inside the regime, and its 5-day result confirms or rejects that grading directly.
Forecast: The forecast uses `BarsSinceLowComponent` with period 30, max_bars 30 and source "close". Its raw value is 30 − k, where k is the bars since the most recent lowest of the last 30 closes. It is standardised over 60 bars (min_periods 20) and negated, giving −x, where x lies in (0, 20] and shrinks as k grows. It is averaged with a constant `BuyAndHoldStrategy` (standardised, +10) at weight 2 against weight 1, so the forecast is (20 − x) / 3. That value runs from 0 to about 6.7 and is never below 0, which keeps the book long only. It is small on the day of a fresh 30-day closing low and grows steadily with each further day the low holds. It is 0 only when x sits at its cap. The regime code keeps the book flat outside falling agitated bars.
Config: 102-02_days-since-lowest-close-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope (OLS) of each case's 5-bar forward return on the forecast at the case's bar. A case is a bar inside the regime, on the non-overlapping 5-bar grid of each window, all coins pooled. The forward return is close[t+5] / close[t] − 1 minus the coin's mean 5-bar return over all windows, which sets the result against holding the coin. Judged before costs.
- Supporting check: none
- Confirm: The slope is positive with t ≥ 2, so longer-held lows are followed by larger excess 5-day returns.
- Reject: The slope is negative with t ≤ −2, so longer-held lows are followed by weaker or falling 5-day returns.
- Inconclusive: Any t between −2 and 2. Also inconclusive when there are fewer than 100 grid cases inside the regime across all coins and windows.
