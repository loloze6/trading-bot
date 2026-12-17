---
idea: 135-02_choppy-agitated-two-day-rise-reversal
brief: 135_choppy-agitated-two-day-move-reverses
data-instruments: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's two-day rise in a choppy, agitated market -> kept: the regime comes from the header, and the rise is measured as a graded size.
- Comparison: the rise against the usual daily move over the past month -> kept: the two-day return is divided by the 30-day standard deviation of daily returns.
- Outcome: a fall over the next ten days, larger the larger the rise -> kept: the short is held 10 bars and sized by the scaled rise.
- Verdict transfer: yes: the test measures the idea's own quantity, in its own regime and over its own horizon, so a confirm or a reject carries over to the idea.
Forecast: The forecast is built from the two-day return in usual daily moves: (close[t]/close[t-2] - 1) / (30-day standard deviation of daily returns x √2). It is standardised against its own past 60 values, negated, then clipped at 0. After a two-day rise it is negative (short), and the larger the rise against the coin's usual daily move, the larger the short, up to the cap of 20. After a two-day fall, or no move, it is 0. The idea claims only rise → fall, so the long side is not built. The code adds the regime, so the book is flat outside choppy agitated bars.
Config: 135-02_choppy-agitated-two-day-rise-reversal_1d_config.json
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Cases are the bars of a non-overlapping 10-bar grid in each window, taken on choppy-agitated bars with forecast < 0. For each case, the outcome is the coin's 10-bar forward return minus the coin's mean 10-bar return over all windows. The measure is the slope of that excess return on the forecast, with its t computed with cases of the same day summed. The idea predicts a positive slope: a more negative forecast is followed by a more negative return.
- Supporting check: The mean excess 10-bar move in the short direction, over the same cases, is above 0.
- Confirm: The slope's t is 2 or more, and the mean excess move in the short direction is above 0.
- Reject: The slope's t is -2 or less: larger rises are followed by smaller falls or by continuation.
- Inconclusive: Any slope t between -2 and 2 is inconclusive, and so is a slope t of 2 or more when the mean short-direction move is 0 or below. The test needs at least 50 cases on at least 30 distinct days; with fewer, the result is inconclusive.
