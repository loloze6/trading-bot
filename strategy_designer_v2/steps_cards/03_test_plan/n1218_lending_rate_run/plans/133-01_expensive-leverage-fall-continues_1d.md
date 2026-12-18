---
idea: 133-01_expensive-leverage-fall-continues
brief: 133_leverage-cost-decides-fall-continuation
data-instruments: BCH, ATOM, ZEC, LDO, FIL, DOGE, GRT, CRV, TRX, ETH, XMR, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the Bitfinex 30-day dollar lending rate stands high against its past 90 days, and the coin has fallen over the last 3 days -> adapted: both conditions form a regime (rate at or above its 90-day mean, 3-day return below 0); inside it the position is graded by how far the rate is above that mean and by how deep the fall is.
- Comparison: the rate against its own past 90 days -> kept: the rate's level divided by its mean over the 90 days before.
- Outcome: the coin keeps falling over the next 5 days, more so the higher the rate and the deeper the fall -> kept: a short position held 5 bars, larger with both strengths.
- Verdict transfer: yes: the test bets on a 5-day continuation only in the idea's situation, sized by the idea's two strengths, so a result in either direction speaks to the idea.
Forecast: The regime detector keeps the book flat unless two conditions hold at the bar's close. First, the Bitfinex lending rate is at or above its mean over the past 90 days (the rate standardised over 90 past values is at least 10). Second, the coin's 3-day return is below 0. The forecast is the equal-weight mean of three parts: - the 3-day return, standardised over 60 bars, which is negative inside the regime and larger the deeper the fall; - the lending rate standardised over 90 bars and negated, which is about -10 or below inside the regime; - the constant +10. The last two together give -(rate excess over its 90-day mean, on the 10 scale). That term is 0 at the regime's edge and grows with the excess. The forecast is therefore always short or zero inside the regime, and its size grows with both the fall's depth and the rate's excess. It is zero outside the regime. The constant is used only to centre the rate on its 90-day mean so that this term starts at 0. It is never a signal of its own.
Config: 133-01_expensive-leverage-fall-continues_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The cases are the bars where the forecast is below 0, sampled on each window's non-overlapping 5-bar grid. For each case, take the coin's 5-bar return minus its mean 5-bar return over all windows, with the sign flipped so that a further fall counts positive. Report the mean of this unusual move and its t, with cases on the same day summed together.
- Supporting check: Split the cases at their median absolute forecast. The mean unusual move of the larger-forecast half, minus that of the smaller half, must be above 0.
- Confirm: The mean unusual move is above 0 with t ≥ 2, and the supporting difference is above 0.
- Reject: The mean unusual move is below 0 with t ≤ -2: falls rebound when leverage is expensive.
- Inconclusive: Any t between -2 and 2, or a confirmed main measure whose supporting difference is not above 0. Fewer than 30 independent case-days, all coins together, is inconclusive whatever the t.
