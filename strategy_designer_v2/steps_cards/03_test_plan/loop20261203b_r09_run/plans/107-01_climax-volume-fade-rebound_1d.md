---
idea: 107-01_climax-volume-fade-rebound
brief: 107_falling-agitated-climax-volume-fade
data-instruments: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: bb4aa76eb5fd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a day within the last five days with volume far above its 20-day average, and no close since below that day's low -> kept: the regime line covers the market, and `ClimaxVolumeFadeComponent` covers the rest (climax 1 to 4 days back, at least 2x its prior 20-day mean volume, lows held on closes), reading 0 outside it.
- Comparison: the climax day's volume against the mean volume of the days after it -> kept: the component's log of climax volume over mean volume since, which grows with the fade.
- Outcome: the coin rises over the next 5 days, more for a larger fade -> kept: a long held 5 bars, sized by the fade.
- Verdict transfer: yes: the situation, the fade measure and the 5-day rise are measured as the idea states them, so a confirmation or a rejection here is one for the idea.
Forecast: One component, `ClimaxVolumeFadeComponent`, with window 4, base_period 20 and multiple 2.0. It is 0 unless a day 1 to 4 days ago traded at least 2x its prior 20-day mean volume and every close since has stayed at or above that day's low. When those hold, it reads ln(climax volume / mean volume since), clipped at 0. It is standardised over its past 60 values (min_periods 20). The forecast is therefore 0 outside the situation and positive inside it, and it grows with the fade. It is never negative, so the book is long only. Code adds the falling-agitated regime, and the book is flat outside it.
Config: 107-01_climax-volume-fade-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The unusual move per case: the coin's 5-bar return from the close of a signal bar, minus the coin's normal 5-bar drift. A case is a forecast rise of at least 2 points, read once per non-overlapping 5-bar grid cell in each window. The measure is the mean of these unusual moves, with its t computed with each day's cases taken together.
- Supporting check: Across the cases, the slope of the unusual move on the forecast at the signal bar is above 0.
- Confirm: The mean unusual move is above 0 with t ≥ 2, and the supporting slope is above 0.
- Reject: The mean unusual move is below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive, and so is a confirming mean whose slope is not above 0. Fewer than 30 independent case-days is inconclusive whatever the t.
