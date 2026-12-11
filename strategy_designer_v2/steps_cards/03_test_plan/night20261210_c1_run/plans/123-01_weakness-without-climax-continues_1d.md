---
idea: 123-01_weakness-without-climax-continues
brief: 123_falling-market-weakness-until-climax
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 1f915a44dd21
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, a coin's 20-day drop -> kept: the code adds the falling regime, and inside it the forecast is graded by the 20-day fall and is 0 when there was no fall.
- Comparison: the effect is stronger the smaller the biggest day (volume over its 90-day mean times range over its 90-day mean) of the past 20 days -> kept: the fall is divided by 1 + the excess of the window's largest volume×range multiple above 1.
- Outcome: a larger further fall over the next 10 days -> kept: a short held for 10 bars.
- Verdict transfer: yes: the forecast is the idea's fall discounted by its climax size, so a short that earns more than holding confirms the idea, and one that earns less rejects it.
Forecast: The forecast uses FallDiscountedByLargestVolumeRangeMultipleComponent with fall_period 20, window 20, base_period 90 and reference "close_ago". Its value is the 20-day fall in percent divided by (1 + max(0, C − 1)), where C is the largest product, over the last 20 days, of a day's volume over its prior 90-day mean and its range over its prior 90-day mean range. The value is standardised against its own past 110 values and then negated. The forecast is therefore 0 when the coin did not fall over 20 days. It is negative (short) otherwise, and grows in size with a deeper fall and with a smaller recent climax. It is never positive (short only). The code adds the falling regime, so the book is flat outside it.
Config: 123-01_weakness-without-climax-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The measure uses non-overlapping 10-bar grid points in each window where the forecast is below 0. At each point, take the short-side excess return: minus (the coin's 10-bar return minus its normal 10-bar drift over all windows). Weight it by |forecast|. The measure is the weighted mean and its t, with cases on the same day summed together. It is judged before costs and against holding the coin.
- Supporting check: Remove each window in turn: the weighted mean short-side excess return stays above 0 with every single window left out. This tests that the effect is not one falling episode.
- Confirm: The weighted mean short-side excess return is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The weighted mean short-side excess return is below 0 with t ≤ -2.
- Inconclusive: The result is inconclusive in three cases: - t is between -2 and 2; - t ≥ 2 but the check fails; - there are fewer than 30 independent grid cases with a non-zero forecast, on at least 20 distinct days.
