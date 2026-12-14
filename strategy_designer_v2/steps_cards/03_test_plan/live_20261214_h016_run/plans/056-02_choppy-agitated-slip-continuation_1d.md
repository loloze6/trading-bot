---
idea: 056-02_choppy-agitated-slip-continuation
brief: 056_choppy-agitated-downdrift-sells-off
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, agitated market, a coin that has fallen over the past 20 days -> adapted: the regime is the code's condition; inside it the 20-day fall is graded, and there is no position when the coin did not fall.
- Comparison: the more it has fallen, the larger the next fall -> kept: the short grows with the size of the past 20-day fall.
- Outcome: the coin falls over the next 20 days, more than usual -> kept: each bet is held 20 bars and judged against the coin's normal 20-day drift.
- Verdict transfer: yes: the book shorts only fallen coins inside the regime, sized by the fall, and is judged on their next 20 days.
Forecast: The forecast uses the coin's 20-day percent return (`PriceEvolutionOnPeriodComponent`, comparison_period 20). It is standardised over its past 60 values (min_periods 20) and clipped at a maximum of 0. When the coin has fallen over 20 days, the forecast is negative (short), and it grows with the depth of the fall up to the cap of -20. When the coin is up or flat over 20 days, the forecast is 0. Outside choppy agitated bars, the regime added by code keeps it at 0.
Config: 056-02_choppy-agitated-slip-continuation_1d_config.json
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: Use bars on a non-overlapping 20-bar grid in each window where the forecast is below 0. On each such bar, compute the coin's drift-removed 20-day return, signed short: (the coin's mean 20-day return over all its windows) minus close[t+20]/close[t] - 1. Measure the mean of this value, with its t computed with the cases of one day summed together.
- Supporting check: On every grid bar in the regime (forecast ≤ 0), compute the Spearman rank correlation between the forecast and the drift-removed forward 20-day return. It must be above 0, meaning deeper past falls are followed by weaker next 20 days.
- Confirm: The main measure's mean is above 0 with t ≥ 2, and the rank correlation is above 0.
- Reject: The main measure's mean is below 0 with t ≤ -2: fallen coins in the regime do better than their usual drift.
- Inconclusive: Any t between -2 and 2, or a confirming t with a rank correlation at or below 0, is inconclusive. So is any result from fewer than 30 cases or fewer than 20 distinct days.
