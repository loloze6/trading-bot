---
idea: 086-02_rejected-rise-share-fall
brief: 086_falling-agitated-rejected-rally-wick
data-instruments: BCH, AVAX, XMR, INJ, GRT, DOGE, FIL, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day in a falling, agitated market that rose above its open and gave the rise back -> kept: the regime line, and OpenRiseGivebackShareComponent (high − close)/(high − open), capped at 1 because no more than the whole rise can be given back.
- Comparison: the larger the share given back, the larger the fall -> adapted: the share given back is graded into the size of the short position.
- Outcome: the coin falls over the next 3 days -> kept: 3 daily bars, short side.
- Verdict transfer: yes: the forecast is the idea's share given back inside its regime, and it is held for its 3-day horizon.
Forecast: OpenRiseGivebackShareComponent (side "rise", cap 1) is the share of the day's rise above its open that the close gave back. It is 0 when the bar never rose above its open or closed at its high, and 1 when the close is back at or below the open. It is standardised against its own past 60 values (min_periods 20) and then negated, so the forecast is short and grows with the share given back. A clip at max 0 keeps it short only. The forecast is 0 on days with no rise given back. The code's regime keeps the book flat outside falling agitated bars.
Config: 086-02_rejected-rise-share-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The slope of the coin's 3-day forward return, minus its normal drift (its mean 3-day return over all windows), regressed on the size of the short forecast. It uses the bars of the regime where the forecast is below 0, on non-overlapping 3-bar grids inside each window. Cases on the same day are summed into one case.
- Supporting check: The mean 3-day excess return in the short direction, −(forward return − drift), over those same cases is above 0.
- Confirm: The slope is negative with t ≤ −2, and the supporting check's mean is above 0.
- Reject: The slope is positive with t ≥ +2, meaning larger shares given back are followed by larger rises against the drift.
- Inconclusive: Any slope t between −2 and +2, or a confirming slope whose supporting mean is not above 0. Fewer than 30 independent case-days is inconclusive whatever the t.
