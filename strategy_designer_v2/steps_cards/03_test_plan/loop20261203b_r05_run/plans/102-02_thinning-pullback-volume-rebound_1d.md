---
idea: 102-02_thinning-pullback-volume-rebound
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
- Situation: a rising, calm market, with the coin pulled back from its 10-day high -> kept: the regime line confines the book to rising calm, and the component reads 0 on the bar that makes the 10-day closing high, so outside a pullback the book is flat.
- Comparison: the faster daily volume shrinks day to day since that high -> kept: minus the least-squares slope of log volume per bar from the high bar to today; the first day after the high reads 0 because a slope needs three bars.
- Outcome: a larger rise over the next 5 days -> kept: hold 5 bars, long only; the position grows with the rate at which volume fades.
- Verdict transfer: yes: the forecast is the idea's own volume-fade rate, inside its own regime, over its own horizon.
Forecast: The forecast is built from `PullbackToAdvanceVolumeFadeComponent` with `period` 10, `source` "close" and `statistic` "log_slope". Its raw value is minus the slope of ln(volume) per day, fitted from the most recent 10-day closing high to today. It is positive when volume has been thinning since the high, and larger the faster it thins. It is negative when volume swells, and 0 on the day of the high and the day after. It is standardised against its own past 60 values (about 10 at a usual fade) and then clipped at 0, because the brief is long only. The forecast is therefore 0 at the high and on swelling-volume pullbacks, and it grows continuously with the speed of the fade. The rising-calm regime is added by code, and the book is flat outside it.
Config: 102-02_thinning-pullback-volume-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the bars of a non-overlapping 5-bar grid in each window where `regime_trend` is rising, `regime_agitation` is calm, and the close is below the 10-day closing high. For each such bar, take the coin's 5-day forward return minus its mean 5-day return over all windows (holding the coin). Regress that excess return on the forecast (`post_pipeline_value` of vol_fade). The measure is the slope's t, with the cases of one day taken together.
- Supporting check: On the grid bars with forecast > 0, the forecast-weighted mean of the 5-day excess return is above 0.
- Confirm: The slope's t is 2 or more, and the supporting check passes.
- Reject: The slope's t is -2 or less. In that case, faster volume fade is followed by a smaller excess rise.
- Inconclusive: A slope t between -2 and 2 is inconclusive, as is a t of 2 or more with the check failing. At least 100 grid cases on at least 60 distinct days are needed; with fewer the result is inconclusive.
