---
idea: 092-01_flat-month-low-breakdown-fall
brief: 092_flat-month-low-breakdown-falls
data-instruments: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
---
Fidelity:
- Situation: a close near the lowest close of the past 30 days -> kept: a regime holds only bars whose close is in the bottom tenth of the 30-day closing range (convention for "near").
- Comparison: the 30-day return's closeness to zero -> adapted: graded, the short shrinks linearly as the 30-day return moves away from zero and reaches zero at the coin's usual 30-day move size.
- Outcome: a larger fall over the next 5 days -> kept: a 5-bar short.
- Verdict transfer: yes: the short exists only at the monthly low and grows as the month is flatter, so its 5-day result answers the idea in both directions.
Forecast: The forecast is computed only when the regime is active, that is when the close sits in the bottom 10 % of its 30-day closing range (Donchian position, period 30, closes, at or below -0.8). On every other bar it is 0. Inside the regime it averages three components with equal weights: - a constant at -10; - the 30-day return, standardised, negated and clipped to 0..10; - the 30-day return, standardised and clipped to 0..10. The two return parts add up to the size of the standardised 30-day return, capped at 10. So the forecast is -(10 - min(|standardised 30-day return|, 10)) / 3: - it reaches about -3.3 when the month's return is zero; - it shrinks linearly as the return grows in either direction; - it is 0 once the return is one usual 30-day move or larger (a deep slide). The forecast is never positive, so the book is short only.
Config: 092-01_flat-month-low-breakdown-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 5 bars
- Main measure: The unusual move per case, short direction, against holding the coin. A case is a short bet (the forecast falls by at least 2 points on its side), read once per non-overlapping 5-bar grid cell of each window. Its unusual move is the coin's 5-bar return from the signal's close, minus the coin's mean 5-bar return over all windows, with the sign flipped for the short. The t uses the cases of one day as a single piece of evidence.
- Supporting check: Split the cases at the median of |forecast| at the signal. The mean unusual move of the flatter-month half minus that of the other half must be above 0.
- Confirm: The mean unusual move is positive (the coin falls more than its drift) with a t of 2 or more, and the supporting check's difference is above 0.
- Reject: The mean unusual move is negative (the coin rises relative to its drift) with a t of -2 or less.
- Inconclusive: These results neither confirm nor reject: - a t between -2 and 2; - a t of 2 or more while the flatter half does not fall more; - fewer than 30 distinct days carrying cases, all coins and windows together.
