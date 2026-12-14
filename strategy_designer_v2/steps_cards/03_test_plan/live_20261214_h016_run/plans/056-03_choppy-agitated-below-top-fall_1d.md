---
idea: 056-03_choppy-agitated-below-top-fall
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
- Situation: in a choppy, agitated market, the close sits below its 60-day highest close -> adapted: the regime is added by code; inside it, the depth below the 60-day closing high is graded (deeper means a larger short).
- Comparison: deeper slips against shallower slips from the 60-day top -> kept: the position size grows with the depth, so deeper and shallower cases are compared through their sizes.
- Outcome: a larger fall over the next 20 days -> kept: a short held 20 daily bars.
- Verdict transfer: yes: the test grades a short by the idea's own depth measure, only inside its regime, over its 20-day horizon.
Forecast: The indicator is the percent distance of today's close below the highest close of the last 60 daily bars, bar t included (`DistanceFromHighComponent`, period 60, source close). It is 0 at a fresh high and negative below it. It is standardised against its own last 60 values, so a usual depth gives about -10 and the cap is -20. The forecast is therefore a short, never a long. It is 0 when the close is at its 60-day closing high and grows linearly in size as the close slips further below. The code adds the choppy-agitated regime, so the book is flat outside it.
Config: 056-03_choppy-agitated-below-top-fall_1d_config.json
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: Take the regime bars where the forecast is below 0, on the non-overlapping 20-bar grid of each window. For each case, compute the coin's 20-bar return minus its mean 20-bar return over all windows (holding). Regress that excess return on the forecast; the t of the slope is read with the cases of one day summed together.
- Supporting check: The mean of minus the excess 20-bar return over the same cases is above 0, so the short earns against holding the coin.
- Confirm: The slope of the excess return on the forecast is positive with t ≥ 2 (a more negative forecast is followed by a lower excess return), and the supporting check passes.
- Reject: The slope is negative with t ≤ -2 (deeper slips are followed by better excess returns).
- Inconclusive: A slope with |t| < 2 is inconclusive, and so is a confirming slope whose supporting check fails. Fewer than 30 independent cases (days) on the grid is also inconclusive, whatever the t.
