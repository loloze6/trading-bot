---
idea: 129-02_calm-uptrend-repeated-thin-up-days
brief: 129_rising-calm-thin-volume-up-day-fades
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 2f0d204ad899
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, the count of the last 5 days that were up days on thin volume -> kept: `ThinVolumeUpDayCountComponent` (window 5) inside the header's rising calm regime.
- Comparison: volume lighter than the coin's 30-day average volume -> kept: each day's volume is compared with the mean of the 30 days before it (base_period 30).
- Outcome: the price falls over the next 5 days, more as the count grows -> kept: a short position that grows with the count, held 5 bars.
- Verdict transfer: yes: the test measures this count, this volume comparison, this regime and this 5-day horizon as the idea states them.
Forecast: The forecast uses one indicator, the number of the last 5 daily bars (today included) that closed up on volume below the mean of their prior 30 days' volume. The count runs from 0 to 5. It is standardised against its own past 60 values, so an average count gives about 10, capped at 20. It is then negated, so the forecast is short. The forecast is 0 when no thin-volume up day is in the window. It grows more negative, one step at a time, with each further thin-volume up day. It never goes positive. Code holds it flat outside the rising calm regime.
Config: 129-02_calm-uptrend-repeated-thin-up-days_1d_config.json
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Cases are the bars where the forecast is below 0, on each window's non-overlapping 5-bar grid. For each case, take the coin's 5-bar return minus the coin's mean 5-bar return over all its windows, and flip its sign so that a fall counts as positive. The measure is the mean of this excess return, weighted by |forecast|. Its t is computed with cases of the same day summed into one.
- Supporting check: The mean excess 5-bar return of cases with a raw count of 2 or more, minus that of cases with a raw count of 1 (read from `last_history_value`). This difference must be below 0, so that more thin-volume up days are followed by a larger fall.
- Confirm: The weighted short-side excess return is positive with t ≥ 2, and the supporting check is below 0.
- Reject: The weighted short-side excess return is negative with t ≤ -2, meaning prices rose more than usual after thin-volume up days.
- Inconclusive: Any t between -2 and 2, or a confirming t whose supporting check is not below 0. The test also needs at least 30 cases falling on at least 30 distinct days; with fewer, the result is inconclusive.
