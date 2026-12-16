---
idea: 133-01_down-day-volume-share-fall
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
- Situation: rising calm market, share of past-10-day volume on down days -> kept: the regime is added by code, and inside it `DownDayVolumeShareComponent` (period 10) measures the share.
- Comparison: volume on down days against up days, larger share means more fall -> kept: the share is centred at half (balance) and graded, so a larger down share gives a larger short.
- Outcome: price falls over the next day -> kept: short positions held 1 bar on daily bars.
- Verdict transfer: yes: the test measures this share inside this regime against next-day returns, so a confirm or a reject applies directly to the idea.
Forecast: The forecast is computed only on rising calm bars (the code adds the regime); it is 0 everywhere else. On each daily close it takes the share of the last 10 days' volume traded on down closes, minus 0.5. It standardises that value against its own past 60 values, negates it and clips it at 0, so it is never long. The forecast is negative (short) when down days carried more than half the volume. The short grows in proportion to how far the down share exceeds half, up to −20. It is 0 when up days carried half or more.
Config: 133-01_down-day-volume-share-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: On rising calm bars with a forecast below 0, compute (forecast/10) × (the next-day return minus that coin's mean daily return over all windows). The measure is the mean of this value, with each day's cases summed into one value and a t-statistic taken across days. A positive result means the shorts gain beyond simply holding the coin.
- Supporting check: Over the same bars, the correlation between the forecast and the next-day excess return is above 0. This means a larger down share is followed by a larger fall.
- Confirm: The main measure's t is 2 or more over at least 100 days, and the supporting check passes.
- Reject: The main measure's t is −2 or less over at least 100 days, meaning shorts on a heavy down-day share lose against holding.
- Inconclusive: Any t between −2 and 2. A confirming t is also inconclusive when the supporting check fails. Any result with fewer than 100 distinct days holding a nonzero forecast is inconclusive.
