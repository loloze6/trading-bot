---
idea: 133-02_broad-rise-coin-pulls-back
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
- Situation: the coin rose over the last 3 days while most of the run's other coins also rose -> kept: both conditions form a regime rule (coin's 3-day return > 0 and the share of other coins up over 3 days > 0.5); the book is flat elsewhere.
- Comparison: the pullback grows with the 3-day rise and with the share of coins that rose -> adapted: inside the regime the short is graded by the 3-day rise and by the up-share above one half.
- Outcome: the coin falls back over the next 5 days -> kept: short, held 5 daily bars.
- Verdict transfer: yes: the test bets only on broad 3-day rises, sized by the idea's two strengths, over its 5-day horizon.
Forecast: The forecast is zero unless two conditions hold at the close: the coin's 3-day percent return is above 0, and more than half of the run's other coins closed higher than 3 days ago. Inside that regime the forecast is short and is the equal-weight mean of two parts. The first part is the coin's 3-day percent return, standardised over 60 bars and negated. The second part is the other coins' 3-day up-share minus 0.5, standardised over 60 bars and negated. Both parts are 0 at the edge of the regime, so the short starts near zero and grows as the coin's rise gets bigger and as more coins rise alongside it. It is never positive.
Config: 133-02_broad-rise-coin-pulls-back_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The unusual move per case. A case is a short bet, read once per 5-bar grid cell. Its unusual move is the coin's 5-bar return from the signal close, minus the coin's mean 5-bar return over all its windows, taken in the short direction. Its t is computed with the cases of one day summed together.
- Supporting check: Split the cases at the median of |forecast|. The mean unusual move of the upper half minus that of the lower half must be above 0.
- Confirm: The mean unusual move is positive (the coin falls against its drift) with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is negative (the coin rises against its drift after broad rises) with t ≤ -2.
- Inconclusive: Anything else is inconclusive: a t between -2 and 2, or t ≥ 2 with a failed check. It is also inconclusive if there are fewer than 100 cases or fewer than 60 distinct days with cases.
