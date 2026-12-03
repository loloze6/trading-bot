---
idea: 093-01_choppy-near-high-continuation-rise
brief: 093_choppy-distance-from-month-high-carries
data-instruments: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: in a choppy market, the close's nearness to its 30-day highest close -> kept: the code adds the choppy profile, and inside it the forecast is graded by that nearness.
- Comparison: the highest close of the past 30 days -> kept: `DistanceFromHighComponent` with `period` 30 and `source` "close".
- Outcome: the nearer the close, the larger the rise over the next 5 days -> kept: horizon 5 bars, long near the high and short far below it, as the brief states.
- Verdict transfer: yes: the forecast grows with nearness to the 30-day closing high inside the choppy profile, so whether its 5-day returns follow the forecast decides the idea.
Forecast: The forecast uses the percent distance of today's close below its highest close of the last 30 days, bar t included. This value is 0 at the high and more negative the further below it. - Scale. The distance is standardised over its last 60 values (`min_periods` 20), which puts it near -10 at its usual depth. - Centring. A standardised `BuyAndHoldStrategy` (+10) is added at equal weight, so the forecast is (x + 10) / 2, x being the standardised distance. - Sign. The forecast is positive (long) when the close is nearer the high than usual, and largest (+5) at the high itself. It is 0 at the usual depth. It is negative (short) when the close is deeper below the high than usual, down to -5 at twice the usual depth or more. - Grading. The forecast changes continuously with the distance. - Profile. The code keeps the book flat outside the choppy profile.
Config: 093-01_choppy-near-high-continuation-rise_1d_config.json
Regime: choppy (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are the bars in the profile (regime active, `dist_high` recorded) on the non-overlapping 5-bar grid of each window. For each case, take the coin's 5-day forward return minus its normal 5-day drift (its mean over all windows). Regress that excess return on the forecast at t, pooled over coins and windows. Report the slope's t, with cases of the same day taken together.
- Supporting check: The position's gain before costs on bars in the profile, minus the gain from the market's own rise (position x the coin's mean daily return), has a positive mean.
- Confirm: The slope is positive with t >= 2, and the supporting check is positive.
- Reject: The slope is negative with t <= -2.
- Inconclusive: Any slope with -2 < t < 2, or a positive slope with t >= 2 whose supporting check is not positive. The test also counts as inconclusive with fewer than 200 grid cases in the profile, or fewer than 100 distinct days.
