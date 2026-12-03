---
idea: 047-03_falling-agitated-range-scaled-rebound
brief: 047_agitated-downtrend-scaled-days-reverse
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day in a falling, agitated market -> kept: the regime line confines the book to falling agitated, and the component is zero on every day that is not down.
- Comparison: the day's fall in units of its 30-day average daily range -> kept: the close-to-close fall divided by the mean high-low range of the last 30 days.
- Outcome: a rise over the next 3 days, larger after larger scaled falls -> kept: long, sized by the scaled fall, held 3 bars.
- Verdict transfer: yes: the test measures the idea's own quantity, in its own regime, over its own horizon, so its verdict is the idea's.
Forecast: One component, `BreakoutInMeanRangesComponent`, with `period` 1, `source` "close", `high_current` 0, `side` "below" and `base_period` 30. It gives max(0, close[t-1] − close[t]) / mean(high − low over the last 30 days): the day's fall in average daily ranges. - It is 0 on up and flat days, and grows continuously with the size of the fall. - It is standardised against its own past 60 values (min_periods 20). The target is 5, not 10, because about half of those past values are zero. At target 10 an ordinary down day would already sit at the cap of 20, and the forecast would stop growing with the fall. At target 5 a typical down day is near +10 and the cap binds only beyond about twice the usual scaled fall. - The forecast is never negative: long only, flat on up days and outside the regime, larger the larger the scaled fall.
Config: 047-03_falling-agitated-range-scaled-rebound_1d_config.json
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: - Use the non-overlapping 3-bar grid of each window (positions 0, 3, 6, … from the window's first row). - A case is a grid bar in the regime with a forecast above 0. - Take each case's return from that bar's close to 3 bars later, minus the coin's mean 3-bar return over all its windows (holding the coin), before costs. - The measure is the mean of that excess return. Its t is computed with cases on the same day summed into one deviation.
- Supporting check: - On the same cases, the least-squares slope of the excess 3-bar return on the forecast (`post_pipeline_value`) must be positive. - Its t must be 1 or more: the larger the scaled fall, the larger the rise.
- Confirm: The idea is confirmed only when both hold: - the main measure's mean excess return is positive with t ≥ 2; - the supporting slope is positive with t ≥ 1.
- Reject: The idea is rejected if either holds: - the main measure's mean excess return is negative with t ≤ −2; - the slope of excess return on the forecast is negative with t ≤ −2.
- Inconclusive: Everything else is inconclusive: - a main t between −2 and 2; - a main t ≥ 2 but a slope t below 1 and above −2; - fewer than 30 distinct case days over all coins and windows.
