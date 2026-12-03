---
idea: 104-02_three-day-range-over-swing-rise
brief: 104_rising-agitated-multiday-range-stretch-lifts
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: bfe330511919
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rising, agitated market, with a coin's high-to-low range over the last 3 days measured against its 20-day daily-return volatility -> kept: the regime comes from the header, and RangeInReturnStdComponent (period 3, vol_period 20) measures the range.
- Comparison: wider ranges against narrower ones ("the wider ... the larger") -> kept: the forecast grows with the measured range, so position size follows it.
- Outcome: a larger rise over the next 5 days -> kept: each bet is held for 5 daily bars, long only.
- Verdict transfer: yes: the test measures this exact range in this regime over this horizon, so its verdict is the idea's.
Forecast: The forecast is the 3-day high-to-low range as a fraction of the close, divided by the standard deviation of the last 20 daily returns. It is standardised against its own past 60 values (minimum 20), so the forecast is about +10 when the stretch is of its usual width and up to +20 when it is twice as wide or more. The measure is never negative, so the forecast is always at or above zero (long only) and grows smoothly with the stretch. The code keeps the book flat outside rising agitated bars.
Config: 104-02_three-day-range-over-swing-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: On the regime bars of the non-overlapping 5-bar grid, split cases into the top third and the bottom third of the forecast. Measure the coin's 5-bar forward return in the top third minus that in the bottom third, using Welch's t. Both groups are in the same regime, so the market's own rise is not credited to the idea.
- Supporting check: In the top third, the mean 5-bar forward return minus the coin's normal 5-bar drift (holding the coin, all windows) is above 0.
- Confirm: The top-minus-bottom difference has a Welch t of 2 or more, and the supporting check passes.
- Reject: The top-minus-bottom difference has a Welch t of -2 or less.
- Inconclusive: A t between -2 and 2, or a confirming t with a failed supporting check. Also inconclusive with fewer than 30 grid cases in either third, all coins and windows together.
