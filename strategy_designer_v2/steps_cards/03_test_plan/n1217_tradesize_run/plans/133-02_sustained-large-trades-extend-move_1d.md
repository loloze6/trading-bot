---
idea: 133-02_sustained-large-trades-extend-move
brief: 133_large-trades-persist-crowd-reverts
data-instruments: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 4ed688ce609c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a three-day move with average trade size above its 30-day norm on each of those days -> kept: `MoveSignedTradeSizeRunExcessComponent` (min_run 3, return_period 3) is 0 unless the last 3 or more days all trade above their norm, and sums each day's excess over the run.
- Comparison: each day's average trade size against the coin's own 30-day norm -> kept: volume / trade_count divided by its 30-day mean (the norm includes the day itself, the component's convention).
- Outcome: the price continues in the move's direction over the next 5 days, more after a longer and higher run -> kept: the position takes the sign of the 3-day move, is sized by the run's summed excess, and is held 5 bars.
- Verdict transfer: yes: the forecast exists only in the idea's situation and points the idea's way, so a continuation or reversal of its cases is the idea's.
Forecast: The forecast comes from one component, `MoveSignedTradeSizeRunExcessComponent`, with period 30, min_run 3, max_bars 60 and return_period 3. Each day's average trade size is volume divided by trade_count. That size is divided by its 30-day mean, which gives a ratio r. The run counts the consecutive days, ending today, on which r is above 1. When the run has fewer than 3 days, the forecast is 0 and no position is held. When it has 3 or more days, the value is the sum of (r − 1) over the run, which grows with each further day and with each day's excess. That value takes the sign of the 3-day return: long after a rise, short after a fall. It is then standardised against its own past values (window 89, min_periods 22). Nothing else is added, so the forecast is 0 whenever the situation is absent.
Config: 133-02_sustained-large-trades-extend-move_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Bars are sampled on a non-overlapping 5-bar grid in each window, keeping the bars where the forecast is not 0. For each case, take the coin's 5-day return minus its normal drift (its mean 5-day return over all windows), signed by the forecast's sign. Compute the mean and its t, with the cases of one day summed into one piece of evidence. This is before costs.
- Supporting check: Among those cases, the slope of the signed excess return on |forecast| is positive (larger runs, larger continuation).
- Confirm: The mean signed excess return is above 0 with t ≥ 2, and the supporting slope is positive.
- Reject: The mean signed excess return is below 0 with t ≤ −2.
- Inconclusive: Any t between −2 and 2 is inconclusive. A main t ≥ 2 with a slope that is not positive is also inconclusive. The test needs at least 100 cases falling on at least 50 distinct days; fewer than that is inconclusive.
