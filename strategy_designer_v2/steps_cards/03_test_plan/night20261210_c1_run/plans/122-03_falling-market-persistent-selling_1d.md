---
idea: 122-03_falling-market-persistent-selling
brief: 122_falling-market-weakness-keeps-falling
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, the share of down days in the coin's past 20 days -> adapted: falling is the header's regime; the share is graded as the share of non-up closes (`UpBarShareOfRiseComponent`, centred at one half), short only above half.
- Comparison: larger share against smaller share -> kept: the position grows with the share.
- Outcome: the coin falls more over the next 10 days -> kept: 10 bars on daily bars, short side.
- Verdict transfer: yes: the test bets short in proportion to the 20-day down-day share inside the falling regime over 10 days, which is the idea's claim.
Forecast: The forecast reads one indicator, `UpBarShareOfRiseComponent` with `period` 20, `gate` "none" and `form` "centred". Its value is the share of up closes over the last 20 days minus 0.5, so it is negative when down days outnumber up days. Flat closes count as not up, which is rare on daily crypto bars. The value is standardised over 60 past values, then clipped at 0 from above. The forecast is therefore 0 when the share of down days is half or less. Above half it is negative (short), and the short grows steadily as the down-day share rises. It is never positive (the brief is short only). Code adds the falling regime, so the forecast is 0 outside it.
Config: 122-03_falling-market-persistent-selling_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The sample is the falling-regime bars on a non-overlapping 10-bar grid in each window. For each bar, the excess return is the coin's 10-bar forward return minus the coin's mean 10-bar return over all its windows (what holding the coin gives). The measure is the least-squares slope of that excess return on the recorded forecast (`post_pipeline_value`), with the cases of one day summed when computing t. A positive slope means a deeper short is followed by a larger fall.
- Supporting check: On grid bars with forecast below 0, the mean of the excess return times the sign of the position is above 0. In plain terms, the shorts beat simply holding the coin before costs.
- Confirm: The idea is confirmed when the slope's t is 2 or more and the supporting check passes.
- Reject: The idea is rejected when the slope's t is -2 or less, meaning deeper shorts are followed by smaller falls or by rebounds.
- Inconclusive: Any t between -2 and 2 is inconclusive. A confirming slope whose supporting check fails is also inconclusive. The test needs at least 60 distinct days with in-regime grid cases, and at least 30 of those days must carry a nonzero forecast. Fewer than that is inconclusive.
