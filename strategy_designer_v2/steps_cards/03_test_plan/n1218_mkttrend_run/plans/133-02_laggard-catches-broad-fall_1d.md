---
idea: 133-02_laggard-catches-broad-fall
brief: 133_laggards-catch-broad-market-moves
data-instruments: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: most of the run's coins fell together over the last 3 days, and this coin fell less than their average -> kept: the breadth of the run's coins over 3 bars, their average 3-day move and the coin's 3-day move against it, as a regime condition
- Comparison: the coin's 3-day move against the run's average, and the average fall against the market's usual 3-day swing -> kept: the coin-minus-market 3-day gap, and the market's 3-day move scaled by its own past size
- Outcome: the coin falls over the next 5 days, more with a wider gap, broader fall and bigger fall -> kept: a short held 5 bars, graded by the three strengths
- Verdict transfer: yes: the test bets exactly the claimed 5-day fall, only in the stated situation, sized by the idea's three strengths.
Forecast: The forecast is zero unless three conditions hold at the bar's close. First, the run's coins' summed average log move over the last 3 bars is below 0 (MarketMoveComponent, period 3). Second, more coins fell than rose over those bars (CoinsMovingTogetherComponent, period 3, below 0). Third, the coin's 3-bar log move minus the market's is above 0 (CoinAgainstMarketComponent, period 3). Inside that situation the forecast is short. It is the equal-weight mean of three standardised strengths: - the gap, standardised over its past 60 values and negated; - the breadth, standardised and kept negative; - the market's 3-day move, standardised over its past 60 values, so its size is counted against the usual 3-day swing, and kept negative. All three terms are negative inside the situation. The short grows continuously as the gap widens, as more coins fall, and as the common fall grows against its usual size. The book is flat outside the situation.
Config: 133-02_laggard-catches-broad-fall_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The unusual move per case, in the short direction. A case is a short bet: a fall of the forecast of at least 2 points, read once per 5-bar grid cell. Its unusual move is the coin's 5-bar return from the signal's close, minus the coin's normal 5-bar drift over all windows, with its sign flipped. The measure is the mean of these, with a t computed from cases summed per day.
- Supporting check: The cases in the top half of the forecast's absolute size have a larger mean unusual move than the cases in the bottom half.
- Confirm: Both must hold: the mean unusual move is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is below 0 with t ≤ -2, meaning the lagging coin rises relative to its drift.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a confirming mean whose check fails. Fewer than 30 distinct days with cases is also inconclusive, whatever the t.
