---
plan: 103-01.g2.d1.b1_wide-cluster-more-coins_1d
idea: 103-01.g2.d1.b1_wide-cluster-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (833 of 833; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar excess return on raw range-expansion ratio: 0.0174343; OLS slope t: 1.92278 (threshold: slope t >= 2 confirms (with check); t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess return of widest third minus narrowest third of ratios: 0.0143553, passed: True
- Counts: grid cases: 379
- Decided by: The slope's t lies between -2 and 2.
- Reading: Bars in the first 20 of a window, whose 20-day return cannot be computed inside the window, are left out of the situation check; the in-situation sample is bars with regime_trend 'choppy' and regime_agitation 'calm' and a positive 20-day return and a recorded range_widening value, on the 0,3,6,... grid of each window; the coin's mean 3-day return is taken over that same grid on all its bars of all windows; thirds are formed by sorting the ratios and splitting the cases into three near-equal groups (np.array_split); fewer than 100 grid cases gives 'not observable' as a minimum count.
- Size: unusual move +1.86 % (t 2.72, the cases of one day together: 198 days) per case over 3 bars, 0.221 of the coin's usual move (8.52 %); normal drift in its direction +0.28 %, total +2.15 %; 244 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.923 (not below 1), 379 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.b1_wide-cluster-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.b1_wide-cluster-more-coins_1d`
Measure: `measure.py`
