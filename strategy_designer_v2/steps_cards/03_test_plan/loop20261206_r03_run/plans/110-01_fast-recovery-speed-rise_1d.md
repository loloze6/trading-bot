---
idea: 110-01_fast-recovery-speed-rise
brief: 110_rising-agitated-fast-recovery-continues
data-instruments: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 2ef1c90c4aa9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising agitated market, the close regains its level from before a sharp fall of the last few days -> adapted: the regime is the code's condition, and "after regaining" becomes "while the regained level holds", with the fall counted from 2 usual moves within 10 days.
- Comparison: the rise is larger the fewer days the recovery took -> kept: the forecast grows as 1 / (days since the fall), scaled by the fall's depth in usual moves.
- Outcome: the price rises over the next 5 days -> kept: each bet is held 5 bars and judged on the 5-day return.
- Verdict transfer: yes: the forecast is non-zero only on regained sharp falls in the regime, and it grows with the speed of the recovery.
Forecast: The forecast uses RecoverySpeedAfterSharpFallComponent with period 10, vol_period 20 and k 2. It looks at the last 10 days for the most recent fall of at least 2 times the prior 20-day return standard deviation. Once the close is back at or above the close before that fall, it reads the fall's depth in usual moves divided by the days since the fall. Otherwise it reads 0. The value is standardised against its own last 60 values (target 10, cap 20). It is never negative, so the book is long only. It is zero when no sharp fall has been regained, larger for deeper falls and quicker recoveries, and it shrinks each day the recovery ages. The code adds the rising agitated regime, so the book is flat outside it.
Config: 110-01_fast-recovery-speed-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The unusual move per case, measured over 5 days. A case is a bet: a rise of the forecast of at least 2 points, read once per 5-bar grid cell. The unusual move is the coin's 5-bar return from the signal's close minus its normal 5-bar drift over all windows. Its t uses the cases of one day summed together.
- Supporting check: Across cases, the slope of the unusual move on the forecast at the signal bar is positive. The check asks for the sign only, not a size.
- Confirm: The mean unusual move is above 0 with t >= 2, over at least 30 cases on distinct days, and the supporting slope is positive.
- Reject: The mean unusual move is below 0 with t <= -2, over at least 30 cases on distinct days.
- Inconclusive: The result is inconclusive in three cases: t is between -2 and 2; the mean is positive with t >= 2 but the slope is not positive; or there are fewer than 30 cases on distinct days.
