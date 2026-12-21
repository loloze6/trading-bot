---
idea: 133-01_broad-fall-coin-rebounds
brief: 133_broad-moves-revert-lone-moves-continue
data-instruments: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: fbb0c4690bf6
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: coin fell over the last 3 days while most of the run's coins also fell -> kept: a regime rule (coin's 3-bar return below 0 and the other coins' 3-bar fall share above 0.5), with the book flat elsewhere.
- Comparison: none -> kept
- Outcome: rebound over the next 5 days, larger the deeper the fall and the wider the fall -> adapted: a long position graded by fall depth and by fall share, held 5 bars.
- Verdict transfer: yes: the test bets long exactly in the idea's situation, sized by the idea's two strengths, over its 5-day horizon.
Forecast: The forecast is active only on bars where the coin's 3-day return is negative and more than half of the run's other coins fell over the same 3 days. On every other bar it is 0. Inside that situation it is the equal-weight mean of two parts. - The first part is the coin's 3-day fall. It is standardised against its past 60 values, negated so that a fall reads positive, and clipped at 0. - The second part is the share of the other coins that fell over 3 days, standardised against its past 60 values. It is always positive. The forecast is therefore positive (long) whenever the situation holds. It grows continuously as the coin's fall deepens and as more coins fall with it.
Config: 133-01_broad-fall-coin-rebounds_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The mean unusual 5-bar move after the idea's cases, in the long direction. Each case is a long bet (a forecast rise of at least 2 points), read once per 5-bar grid cell. Its move is the coin's return over the next 5 bars minus the coin's mean non-overlapping 5-bar return over all windows. Cases on the same day are pooled into one before the t is computed.
- Supporting check: The cases in the top half by forecast must have a higher mean unusual 5-bar move than the cases in the bottom half (a difference above 0).
- Confirm: The mean unusual move is positive with t ≥ 2 over at least 30 independent days, and the supporting check passes.
- Reject: The mean unusual move is negative with t ≤ -2 over at least 30 independent days.
- Inconclusive: Any t between -2 and 2 is inconclusive. A positive t ≥ 2 whose supporting check fails is inconclusive. Fewer than 30 independent days of cases is inconclusive whatever the t.
