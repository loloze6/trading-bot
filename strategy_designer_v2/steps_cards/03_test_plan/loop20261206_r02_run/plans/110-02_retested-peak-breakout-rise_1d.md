---
idea: 110-02_retested-peak-breakout-rise
brief: 110_rising-calm-old-peak-clearance
data-instruments: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a close above an earlier peak -> adapted: the ResistanceBreakTouchCountComponent is non-zero only on the bar a close crosses a prior swing-high close; "after" becomes "while", and the 20-bar hold carries it to the horizon.
- Comparison: the more approaches that turned down below the peak while it stood, the larger the rise -> kept: the size grows with N, the number of swing-high closes within 2% of the cleared peak; the close's margin above the peak grades the "closes above" threshold.
- Outcome: the coin rises over the next 20 days -> kept: 20-bar return against the coin's normal drift, long only.
- Verdict transfer: yes: the test measures clearances of old peaks, sized by the count of failed approaches, over the idea's 20 days, inside its regime.
Forecast: One component, ResistanceBreakTouchCountComponent (period 90, side 2, band 2.0, cross_period 1). It is 0 on every bar except one: the bar whose close first rises above a prior swing-high close in the last 90 days. On that bar it equals N x the percent margin of the close above that peak, where N counts the swing-high closes within 2% of the peak, the peak included, so it grows with the number of approaches that turned down below it. It is put on the forecast scale by `standardise` (window 90, min_periods 22) and clipped at 0, so it is long only and is never negative. The forecast is positive only on clearance bars, larger the more approaches and the larger the clearance, and zero everywhere else. Code adds the rising-calm regime and the 20-bar hold. One caveat: if no clearance occurred in the prior 90 bars, the standardise base is 0 and that bar reads 0.
Config: 110-02_retested-peak-breakout-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: Take each case, meaning a rise of the forecast of at least 2 points, read once per 20-bar grid cell. Measure the coin's 20-bar return from the close of that bar, minus the coin's normal 20-bar drift (holding the coin). Report the mean of these unusual moves and its t, with cases on the same day taken together.
- Supporting check: Over the cases, the slope of the unusual move on the entry forecast (`post_pipeline_value` of peak_clear) is above 0. This tests that more approaches give a larger rise.
- Confirm: The mean unusual move is above 0 with t >= 2, and the slope check is positive.
- Reject: The mean unusual move is below 0 with t <= -2.
- Inconclusive: Anything else is inconclusive: |t| < 2, or t >= 2 with a slope at or below 0. At least 30 cases on at least 30 distinct days are needed; with fewer, the test is inconclusive.
