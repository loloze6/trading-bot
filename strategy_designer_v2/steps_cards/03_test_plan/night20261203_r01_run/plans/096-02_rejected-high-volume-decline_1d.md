---
idea: 096-02_rejected-high-volume-decline
brief: 096_rising-agitated-rejected-new-high
data-instruments: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising agitated market, a day making a new 20-day high that closes back down its range -> kept: a regime condition (high above the prior 20 days' highs, close in the lower half of the day's range); the code adds rising agitated.
- Comparison: the day's volume against its average of the past 20 days -> kept: graded, the forecast grows with that ratio.
- Outcome: a fall over the next 3 days, larger with heavier volume -> kept: a short held 3 bars, sized by the volume ratio.
- Verdict transfer: yes: the test holds a short only on rejected new-high days and sizes it by the idea's own volume ratio, so its result is the idea's result.
Forecast: A bar counts only when all four of these hold. First, its range reaches beyond the prior 20 bars' range (`RangeCompressionRatioComponent`, short 20, long 21, exclude_current 2, compression above 0). Second, its close is above the prior 20-bar low. Third, its low did not pierce that prior low. Together, these three mean the extension is a new 20-day high. Fourth, the close sits in the lower half of the day's range (close location below 0.5). On these bars, the forecast is minus the standardised volume ratio: today's volume over the mean of the prior 20 days' volumes, scaled by `standardise` (window 60, min_periods 20) and then negated. It is always short on these bars, about -10 at a usual volume ratio, and more negative the heavier the day's volume, capped at -20. On every other bar it is 0.
Config: 096-02_rejected-high-volume-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The cases are the bars with a forecast below 0, counted once per 3-bar grid cell of each window. For each case, take the coin's 3-bar return from the signal bar's close, minus the coin's mean 3-bar return over all windows. Regress that drift-adjusted return on the size of the forecast (abs forecast). The t of the slope is computed with the cases of one day taken together.
- Supporting check: The mean drift-adjusted 3-bar return over the cases is below 0, so the short side gains against holding.
- Confirm: The slope is at or below -2 in t (heavier volume, larger fall) and the supporting check passes, with at least 30 cases.
- Reject: The slope is at or above +2 in t (heavier volume, smaller fall or a rise), with at least 30 cases.
- Inconclusive: A slope t between -2 and +2, or a confirming slope with a mean return at or above 0, or fewer than 30 cases.
