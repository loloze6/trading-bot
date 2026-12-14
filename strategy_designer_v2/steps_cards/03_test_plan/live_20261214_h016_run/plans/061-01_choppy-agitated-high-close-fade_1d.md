---
idea: 061-01_choppy-agitated-high-close-fade
brief: 061_choppy-agitated-high-close-fades
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: e74b78c625b8
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, agitated market, how near the daily close sits to the day's high within the high-low range -> kept: the close's location in the day's range, graded, inside the header's choppy agitated regime
- Comparison: the nearer to the high, the larger the fall -> kept: the short grows with the close location
- Outcome: the price falls over the next two days -> kept: 2-bar return after the close, short side
- Verdict transfer: yes: the forecast is the idea's own close location, in its regime, judged over its two-day horizon.
Forecast: On every daily bar, take the close's location in that day's range, (close - low) / (high - low). It is 0 at the low and 1 at the high. Standardise it against its own past 60 values, so a usual close sits near 10. Then negate it, so the book is always short or flat. The forecast is 0 when the close is at the day's low and grows into a larger short the nearer the close is to the high, up to the cap of -20. It never goes above zero (the brief is short only). The code adds the choppy agitated regime, so the book holds nothing outside it.
Config: 061-01_choppy-agitated-high-close-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: Use the bars in the regime with a non-zero forecast, on each window's non-overlapping 2-bar grid. For each such case, take the coin's 2-bar return minus its mean 2-bar return over all windows (holding the coin). Regress that excess return on the size of the short (|forecast|), cases of one day summed. The measure is the slope's t.
- Supporting check: The mean excess 2-bar return of the cases in the top third of |forecast| (closes nearest the high) is below 0.
- Confirm: The slope's t is -2 or less (larger shorts are followed by larger falls beyond the coin's drift), and the top third's mean excess return is negative.
- Reject: The slope's t is +2 or more (closes nearer the high are followed by relatively higher prices).
- Inconclusive: Any slope t between -2 and +2. A t of -2 or less with the top third's mean excess return at or above 0 is also inconclusive. Fewer than 100 independent cases across all coins and windows is inconclusive whatever the t.
