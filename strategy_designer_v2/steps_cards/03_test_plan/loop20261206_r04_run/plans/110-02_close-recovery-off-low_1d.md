---
idea: 110-02_close-recovery-off-low
brief: 110_falling-agitated-lower-wick-rebound
data-instruments: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a day closes above its low -> kept: the regime is the brief's line, added by code, and the close's height above the day's low is computed inside it.
- Comparison: that height counted against the average daily high-to-low range over the past 20 days -> kept: BreakoutInMeanRangesComponent divides it by the 20-day mean bar range, today's bar included.
- Outcome: the coin rises more over the next 3 days the farther the close is above the low -> kept: the position grows with the measure and is held 3 daily bars.
- Verdict transfer: yes: the forecast is the idea's own measure, graded and long-only inside its regime, so its 3-day result answers the idea directly.
Forecast: The forecast is the close's height above the day's low, divided by the mean high-to-low range of the last 20 days with today included. It uses BreakoutInMeanRangesComponent with period 1, base_period 20, side "above", high_current 1, base_exclude_current 0, source "high" and extreme "low". Standardise then scales it against the mean of its own last 60 values, so a usual recovery reads about +10, capped at +20. The forecast is 0 when the close is at the low, and it grows linearly as the close sits farther above the low in usual ranges. It is never negative, so the strategy is long only. It is active only on bars the regime code classes as falling agitated, and is 0 everywhere else.
Config: 110-02_close-recovery-off-low_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: On falling-agitated bars, take a non-overlapping 3-bar grid in each window. Regress each coin's 3-day return minus its mean 3-day return over all windows (holding) on the bar's forecast. The result is the slope's t, with cases of the same day summed into one.
- Supporting check: The cases in the top third by forecast have a mean 3-day return in excess of holding that is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less: a larger recovery off the low is followed by a smaller excess rise.
- Inconclusive: A t between -2 and 2, or a t of 2 or more while the top third's excess return is not above 0. Fewer than 100 grid cases, or cases falling on fewer than 60 distinct days, are inconclusive whatever the t.
