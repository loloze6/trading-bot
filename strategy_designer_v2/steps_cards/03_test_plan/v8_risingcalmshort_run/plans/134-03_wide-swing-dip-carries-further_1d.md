---
idea: 134-03_wide-swing-dip-carries-further
brief: 134_rising-calm-wide-swing-coins-fall
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d87eb19406af
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a coin that has fallen over the past 3 days -> kept: the regime line plus a detector rule (3-day return below 0) keep the book flat outside the situation.
- Comparison: the larger the 3-day fall and the larger the 20-day mean absolute daily move -> kept: both are graded, and their standardised sum sizes the short.
- Outcome: price keeps falling over the next 7 days -> kept: a short held 7 bars, judged against the coin's normal 7-day drift.
- Verdict transfer: yes: the book is short only in the idea's situation, and its size grows with both named strengths over the idea's 7-day horizon.
Forecast: The forecast exists only on bars of the rising calm regime, which code adds, and only when the 3-day return is below 0. A detector rule sends those bars to the "trending" slot; every other bar is flat. On those bars the forecast is the equal-weight mean of two parts. The first is the 3-day percent return, standardised over 60 bars (min 20) and clipped at 0 from above; it is negative and grows with the fall. The second is the mean absolute 1-day return over 20 bars, standardised over 60 bars (min 20) and negated; it is about -10 at the coin's usual swing and larger with a larger swing. The forecast is always zero or negative (short only). Its size grows with the depth of the fall and with the swing level, up to the cap of 20.
Config: 134-03_wide-swing-dip-carries-further_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: Use the non-overlapping 7-bar grid of each window, keeping grid bars with forecast < 0. For each case compute the coin's 7-bar return minus its mean 7-bar return over all windows, sign-flipped for the short. Take the mean of that excess weighted by |forecast|. Its t is computed with the cases of one day summed.
- Supporting check: The mean short-side excess of the cases in the top third of |forecast| is greater than that of the bottom third.
- Confirm: The weighted mean short-side excess is above 0 with t ≥ 2, on at least 30 independent cases, and the supporting check passes.
- Reject: The weighted mean short-side excess is below 0 with t ≤ -2 (the coin rose more than its drift after these falls), on at least 30 independent cases.
- Inconclusive: Any t between -2 and 2, a confirming t whose supporting check fails, or fewer than 30 independent cases.
