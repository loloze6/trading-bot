---
idea: 096-01_rejected-high-shadow-decline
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
- Situation: in a rising agitated market, a day making a new 20-day high that closes back down its range -> kept: a regime of the detector (the day's high above the prior 20 days' highs with no new 20-day low, close in the lower half of the day's range by convention) inside the header's regime.
- Comparison: upper shadow against the coin's average daily range of the past 20 days -> kept: the upper shadow divided by the mean high-low range of the prior 20 days.
- Outcome: the price falls over the next 3 days, more for a longer shadow -> kept: a short position, larger with the shadow, held 3 bars.
- Verdict transfer: yes: the test takes positions only on rejected new-high days in the regime, sized by the idea's own ratio, and judges the 3-day fall that the idea predicts.
Forecast: Outside the situation, the forecast is 0. The situation needs four checks on the same day. First, the 20-bar range before today must be narrower than the 21-bar range that includes today, so today extended the range. Second, the close must be at or above the prior 20-day low. Third, the low must not have pierced that prior low and then been reclaimed. Together, the second and third checks mean today's low is not a new 20-day low, so the range was extended on the upside: today's high is a new 20-day high. Fourth, the close must sit in the lower half of the day's high-low range. Inside the situation, the forecast is minus the upper shadow (high minus the higher of open and close) divided by the mean daily range of the 20 prior days. That ratio is standardised against its own past 60 values with target 4, so that typical rejection days land between about -8 and -20 rather than all at the cap. The forecast is always zero or negative (short only), and the short grows linearly with the length of the shadow.
Config: 096-01_rejected-high-shadow-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Each case is a new short bet, read once per 3-bar grid cell. For each case, take the coin's 3-bar return from the signal bar's close, minus the coin's normal 3-bar drift across all its windows, with the sign flipped so that a fall counts as positive. The measure is the mean of this over the cases, with its t computed with same-day cases summed together.
- Supporting check: The Spearman correlation between the case's |forecast| and its sign-flipped, drift-removed 3-bar move must be above 0, so that longer shadows are followed by larger falls.
- Confirm: The mean drift-removed fall is above 0 with t ≥ 2, and the supporting correlation is above 0.
- Reject: The mean drift-removed fall has t ≤ -2, meaning the coin rises more than its usual drift after rejected new highs.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is t ≥ 2 with a correlation at or below 0. So is any result with fewer than 30 cases, or with cases falling on fewer than 30 distinct days.
