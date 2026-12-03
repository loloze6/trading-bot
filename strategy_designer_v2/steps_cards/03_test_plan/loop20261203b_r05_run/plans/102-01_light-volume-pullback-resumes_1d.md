---
idea: 102-01_light-volume-pullback-resumes
brief: 102_rising-calm-quiet-pullback-resumes
data-instruments: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b9eef4228665
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, a coin has pulled back from its 10-day high -> kept: the regime is the header's; the component reads 0 on a bar that makes the 10-day high, and nonzero only once a pullback from it has started.
- Comparison: mean daily volume of the pullback days (from the high to today) against that of the 10 advance days up to the high -> kept: ln(advance mean / pullback mean) over exactly those bars.
- Outcome: the lighter the pullback volume, the larger the coin's rise over the next 5 days -> kept: a long position graded by the volume fade, held 5 bars.
- Verdict transfer: yes: the test measures the same windows, condition and 5-day rise, so its verdict is the idea's.
Forecast: The forecast uses one component, PullbackToAdvanceVolumeFadeComponent (period 10, advance_period 10, source "high", statistic "log_ratio"). Its value is the log of the mean volume of the 10 bars ending at the most recent 10-day high, over the mean volume of the bars since that high. It is 0 on a bar that makes the high. It is positive when the pullback trades lighter than the advance, and negative when it trades heavier. The value is standardised over its past 60 values (min_periods 20), so its usual size is about 10. It is then clipped at 0, because the brief is long only. The forecast is therefore positive and grows as the pullback's volume thins against the advance. It is zero on new-high bars and on pullbacks made on equal or heavier volume. The book holds nothing outside rising calm bars, a regime the code adds.
Config: 102-01_light-volume-pullback-resumes_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the rising calm bars of a non-overlapping 5-bar grid in each window, whose forecast is above 0. For each case, the outcome is the coin's 5-bar return minus its mean 5-bar return over all windows (holding the coin). The measure is the slope of that excess return on the forecast. Its t is read with the cases of one day taken together.
- Supporting check: The same cases' mean excess 5-bar return, weighted by forecast, must be above 0.
- Confirm: The idea is confirmed when the slope's t is 2 or more and the forecast-weighted mean excess return is above 0.
- Reject: The idea is rejected when the slope's t is -2 or less.
- Inconclusive: Any slope t between -2 and 2 is inconclusive. So is a slope t of 2 or more with a weighted mean excess return of 0 or less. Fewer than 40 grid cases with a positive forecast, on fewer than 30 distinct days, is also inconclusive whatever the t.
