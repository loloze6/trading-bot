---
idea: 094-01_falling-market-low-close-continuation
brief: 094_falling-month-low-close-continues
data-instruments: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: in a falling market, a down day closing near its low -> adapted: the profile "falling" is added by code; "down day" (close below the prior close) and "near its low" (close in the lower half of the day's range, per the brief's contrast with the "upper part") are regime rules; inside the regime the position is graded by how close the close is to the low.
- Comparison: none -> kept
- Outcome: a further fall over the next 3 days, larger the nearer the close to the low -> kept: short, held 3 bars, sized by the close's nearness to the low.
- Verdict transfer: yes: the book is short only on down days closing low in their range in falling coins, held 3 days and sized by nearness to the low, which is exactly the claim.
Forecast: On daily bars the detector needs two things on a bar. The first is a down day: the 1-day return from `PriceEvolutionComponent` (period 1, scaling factor 1) is below 0. The second is a close in the lower half of the day's range: `CloseLocationInRangeComponent` with reference "high" is at least 0.5. When both hold, the bar is in the mean_reversion regime; every other bar is flat. Code adds the falling profile on top, so outside a falling market the book is also flat. Inside the regime, the forecast is the close's nearness to the day's low, (high − close)/(high − low), standardised over its own past 60 values and then negated. The forecast is therefore always short, never positive. It is about −10 when the close sits at mid-range and grows toward the −20 cap as the close reaches the low.
Config: 094-01_falling-market-low-close-continuation_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 3 bars
- Main measure: The coin's return over the 3 bars after each case, minus the coin's normal 3-day drift (its mean over all windows), taken in the short direction. A case is a short bet on a non-overlapping 3-bar grid. Cases on the same day are pooled into one, and the t of the mean is reported.
- Supporting check: Among the cases, split by nearness to the low: deep cases have `low_close` raw value of 0.75 or more, the others are below 0.75. The check passes when the deep cases' mean short-direction unusual move exceeds the others' (deep minus shallow above 0).
- Confirm: The mean unusual move in the short direction is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move in the short direction has t ≤ −2, meaning the coin rebounds after these days.
- Inconclusive: Any t between −2 and 2. A confirming main measure with a failing check is also inconclusive. At least 30 independent case-days are needed across coins and windows; with fewer, the result is inconclusive.
