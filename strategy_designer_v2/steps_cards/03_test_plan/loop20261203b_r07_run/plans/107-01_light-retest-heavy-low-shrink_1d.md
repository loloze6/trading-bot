---
idea: 107-01_light-retest-heavy-low-shrink
brief: 107_choppy-agitated-light-volume-retest
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 85ae75332ca5
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy, agitated market; the close back near the lowest low of the past 30 days, a low made on heavy volume, the retest on lighter volume and not closing well below the low -> adapted: choppy agitated is the header regime; "near the low", "not well below" (2 percent band, the component's convention) and "low made on heavy volume" (the low day at 1.5 times or more its prior 20-day mean volume, convention) are detector rules; "lighter volume" is graded from zero inside them.
- Comparison: the retest day's volume against the volume of the day that made the low -> kept: the log of the low day's volume over the retest day's volume sets the size of the position.
- Outcome: the price rises over the next 5 days, more the more volume has shrunk -> kept: long only, held 5 bars, size growing with the shrinkage.
- Verdict transfer: yes: the config holds a position only on light-volume retests of a heavy-volume 30-day low in choppy agitated markets, sized by the volume shrink, so its 5-day result is the idea's.
Forecast: Inside the header regime, the detector selects bars where both rules hold. The 30-day prior low (bars t-30 to t-1, bar t excluded) was made on a day whose volume was at least 1.5 times its prior 20-day mean. The close sits between 2 percent below and 2 percent above that low. On those bars the forecast is PriorLowRetestVolumeShrinkComponent (period 30, band 2), which is ln(low-day volume / today's volume), clipped at 0, times the close's nearness to the low. It is standardised over 60 bars (min 20). It is zero when today's volume is at or above the low day's. It is positive and grows as today's volume shrinks against the low day's and as the close nears the low. It is never negative (long only). On every other bar the forecast is 0.
Config: 107-01_light-retest-heavy-low-shrink_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Take each case, meaning a bet (a rise of the forecast of at least 2 points), once per 5-bar grid cell of its window. Measure its unusual move: the coin's 5-bar return from the signal's close, minus the coin's mean 5-bar return over all windows (holding). Report its mean and its t, with cases on the same day summed together, before costs.
- Supporting check: Across the cases, the Spearman rank correlation between the forecast at the signal and its unusual move is above 0.
- Confirm: The mean unusual move is above 0 with t of 2 or more, and the rank correlation is above 0.
- Reject: The mean unusual move is below 0 with t of -2 or less.
- Inconclusive: Any t between -2 and 2, or a confirming t with a rank correlation of 0 or below, or fewer than 30 cases (or fewer than 20 distinct days).
