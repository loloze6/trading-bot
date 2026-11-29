---
idea: 092-03_light-volume-range-low-fall
brief: 092_flat-month-low-breakdown-falls
data-instruments: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6273076d1c09
---
Fidelity:
- Situation: a close near the lowest close of the past 30 days, after a flat 30 days -> kept: a regime that requires the close to be within 2 % of its 30-day closing low and the 30-day return to be between -10 % and +10 % (conventional levels, since the idea gives none).
- Comparison: that day's volume against its average over the past 30 days, the lighter the larger -> kept: the log of today's volume over the mean of the prior 30 days, graded.
- Outcome: a larger fall over the next 5 days -> kept: a short position held 5 bars.
- Verdict transfer: yes: the test measures the idea's situation, its volume comparison and its 5-day fall as the idea states them.
Forecast: The forecast is zero outside the situation. The situation needs two things: the close is within 2 % above its lowest close of the last 30 days (bar t included), and the 30-day return lies between -10 % and +10 %. Inside the situation, the forecast is the log of today's volume over its mean over the 30 prior days. That value is standardised over 60 bars, which keeps its sign, and clipped at 0 from above. The forecast is 0 at average or heavier volume. It is negative (short) on lighter days and grows in size, up to -20, the lighter the day. It is never positive.
Config: 092-03_light-volume-range-low-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 5 bars
- Main measure: The cases are short bets: a fall of the forecast of at least 2 points, read once per 5-bar grid cell. For each case, take the 5-bar return from the signal's close minus the coin's normal 5-bar drift (holding the coin), in the short direction. The measure is the mean of that unusual move, with its t computed with cases of the same day taken together.
- Supporting check: On grid bars inside the situation, the Spearman correlation between the forecast and the 5-bar return minus drift is above 0. A lighter day gives a more negative forecast, so it should be followed by a lower return.
- Confirm: The mean unusual move in the short direction is above 0 with t ≥ 2, over at least 30 cases, and the supporting check passes.
- Reject: The mean unusual move in the short direction is below 0 with t ≤ -2, over at least 30 cases: the coin rises after light-volume lows.
- Inconclusive: Any t between -2 and 2, a confirming main measure whose supporting check fails, or fewer than 30 cases.
