---
idea: 093-02_month-fall-continuation-peaks-moderate
brief: 093_moderate-monthly-falls-keep-sliding
data-instruments: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
---
Fidelity:
- Situation: the coin's 30-day return is below zero, in its own usual daily moves -> adapted: "after" made "while", as a regime on the 30-day volatility-scaled return below 0.
- Comparison: moderate monthly falls against the largest collapses -> kept: the forecast is hump-shaped in the depth. It is largest at the coin's usual depth and fades to 0 at twice that depth.
- Outcome: the price falls over the next 3 days, more after moderate falls than after extreme ones -> kept: a short held 3 bars, sized by the hump.
- Verdict transfer: yes: the shorts measure the continuation, and the moderate-against-extreme check measures the hump.
Forecast: The forecast uses one quantity, the 30-day return divided by the 20-day standard deviation of daily returns times √30 (VolatilityScaledReturnComponent, period 30, vol_period 20). - The regime is on only while this quantity is below 0. On every other bar the book is flat. - Inside the regime, x is the quantity standardised (60/20). It is negative, about -10 at a usual-size depth and capped at -20. - The forecast is the weighted mean of x (weight 1) and signed_power(x, exponent 2) (weight -0.5). With a = |x| this gives 2·(-a + 0.05a²). - The forecast is always ≤ 0, so the book is short only. Its size grows from 0 to -10 at the usual depth (a = 10). It then shrinks back to 0 at twice the usual depth (a = 20, an extreme collapse).
Config: 093-02_month-fall-continuation-peaks-moderate_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 3 bars
- Main measure: The forecast-weighted mean of the coin's 3-day return in the short direction, minus the coin's normal 3-day drift over all windows. It uses the cases on the non-overlapping 3-bar grid where the forecast is below 0. Its t is computed with cases of one day taken together.
- Supporting check: Among regime bars on the same grid, compare the drift-adjusted 3-day fall after moderate depths against extreme depths, using Welch's t on moderate minus extreme. - Moderate depth: `fall` post_pipeline_value between -15 and -5. - Extreme depth: `fall` post_pipeline_value at or below -15.
- Confirm: Both of these hold: - the main measure is above 0 with t ≥ 2; - moderate depths fall more than extreme depths, with t ≥ 2.
- Reject: Either of these holds: - the main measure has t ≤ -2: moderate slides rebound; - the check has t ≤ -2: extreme collapses continue more than moderate ones.
- Inconclusive: Any other result is inconclusive, including t between -2 and 2 on either measure. The test also needs at least 30 days with short cases, and at least 20 cases in each of the moderate and extreme groups. Fewer cases is inconclusive.
