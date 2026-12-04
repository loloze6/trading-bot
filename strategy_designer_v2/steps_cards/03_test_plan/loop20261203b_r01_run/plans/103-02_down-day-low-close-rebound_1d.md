---
idea: 103-02_down-day-low-close-rebound
brief: 103_choppy-agitated-sharp-fall-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day for the coin in a choppy, agitated market -> kept: the down day is a detector rule (1-bar return below 0), and the regime is added by code.
- Comparison: the nearer the close sits to the day's low within the day's range -> kept: the forecast is graded by (high - close) / (high - low) on down days.
- Outcome: a larger rise over the next day -> kept: the long position is held 1 bar and is larger the nearer the close is to the low.
- Verdict transfer: yes: the test measures the idea's own condition, its own grading and its own one-day outcome.
Forecast: Positions exist only on down days (close below the prior close) inside the choppy agitated regime. On every other bar the slot is null and the book is flat. On a down day the forecast is the close's location from the day's high, (high - close) / (high - low), from CloseLocationInRangeComponent with reference "high". It is standardised over its past 60 values (min_periods 20), so the forecast is near 0 when the close is at the high, about +10 at a usual location, and up to +20 when the close is pinned at the low. The forecast is never negative (long only) and grows linearly as the close nears the low.
Config: 103-02_down-day-low-close-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: Pool all coins and windows. On bars with forecast > 0, regress the coin's next-day return (close[t+1] / close[t] - 1) minus the coin's mean daily return over all windows on the forecast. Read the slope's t, with cases on the same day summed into one deviation per day.
- Supporting check: On the same bars, the mean excess next-day return of the cases in the top third of the forecast must be above 0.
- Confirm: The slope's t is 2 or more and the top-third mean excess return is positive.
- Reject: The slope's t is -2 or less.
- Inconclusive: A t between -2 and 2, or a confirming slope whose top-third mean is not positive. At least 100 down-day cases in the regime, on at least 60 distinct days, are needed for any verdict; with fewer the result is inconclusive.
