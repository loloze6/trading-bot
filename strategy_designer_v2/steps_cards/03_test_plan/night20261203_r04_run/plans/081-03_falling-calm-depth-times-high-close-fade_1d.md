---
idea: 081-03_falling-calm-depth-times-high-close-fade
brief: 081_calm-downtrend-high-close-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 47224053f45c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, calm market, and a day closing in the upper half of its own range -> adapted: the falling-calm regime is added by code; "upper half" is a regime rule (close location >= 0.5), and the book is flat outside it.
- Comparison: the fall grows with the 60-day decline depth times the close's nearness to the day's high -> kept: the short is sized by the close's location in the range times the 60-day fall in percent.
- Outcome: the price falls over the next day -> kept: a 1-bar horizon, judged against the coin's usual drift.
- Verdict transfer: yes: the forecast is short exactly on falling-calm upper-half-close days, scaled by the idea's product, and is judged on the next day's move against drift.
Forecast: The forecast exists only on bars whose close sits in the upper half of the day's range, inside the falling-calm regime that code adds. On other bars it is 0. On those bars it reads `CloseLocationTimesPriorDeclineComponent` (decline_period 60), which is the close's location in the day's range (0 at the low, 1 at the high) times the 60-day fall in percent. The component is standardised over 61 bars, minimum 20, and then negated. So the forecast is short, or zero when the coin did not fall over 60 days. Its size grows with the depth of the decline and with how near the close sits to the high. It is never long.
Config: 081-03_falling-calm-depth-times-high-close-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: The cases are the bars with a forecast below 0, each on its own 1-bar grid cell. For each case, compute the unusual move in the short's direction: minus (the next-day return minus the coin's mean daily return over all its windows). Take the mean of these unusual moves weighted by abs(forecast), with its t. Cases from the same day are summed into one piece of evidence.
- Supporting check: Split the cases by abs(forecast) at the median. The mean unusual move in the larger half minus the mean in the smaller half must be above 0.
- Confirm: The weighted mean unusual move is above 0 with t >= 2, and the supporting check passes.
- Reject: The weighted mean unusual move is below 0 with t <= -2.
- Inconclusive: These are inconclusive: - any t between -2 and 2; - t >= 2 with a supporting check that fails; - fewer than 100 cases, or cases on fewer than 50 distinct days.
