---
idea: 133-03_broken-tested-low-runs-down
brief: 133_repeated-tests-wear-out-levels
data-instruments: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: close below a low it bounced from several times in 90 days -> adapted: "after closing below" becomes "while closing below"; "several" becomes a regime of 3 or more swing-low touches within 2 % of the broken level.
- Comparison: the more often the low held, the larger the fall -> kept: the forecast scales with the broken level's touch count, times the close's depth under it.
- Outcome: keeps falling over the next 5 days -> kept: a short held 5 bars, judged on the 5-day return against the coin's drift.
- Verdict transfer: yes: the book is short only while a much-tested 90-day low is broken, and larger the more often it was tested, so a fall after such breaks confirms the idea and a rebound rejects it.
Forecast: The regime first checks for a broken support level. It uses swing lows over the 90 bars before bar t, each turned up with 2 bars on each side. It takes the nearest swing low at or above the close and counts the swing lows within 2 % of it. The book is active only when that count is 3 or more; otherwise it is flat. Inside the regime the forecast comes from TouchWeightedSupportBreakDepth (period 90, side 2, band 2.0): the touch count of the broken level times the close's percent depth below it. It is standardised over 90 bars and negated, so it is always short or zero. It is 0 at the level and grows as touches add up and the close sinks further under the level.
Config: 133-03_broken-tested-low-runs-down_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The cases are the short bets (rises of the short forecast of at least the band), taken on each window's non-overlapping 5-bar grid. For each case, take the coin's 5-bar return from the signal close minus the coin's mean 5-bar return over all windows, signed for a short. Report the mean of these values and its t, with cases on the same day pooled.
- Supporting check: Split the cases by the broken level's touch count (the recorded raw value divided by the depth, or recomputed from prices) at the median. The mean short-signed unusual move of the high-count half minus that of the low-count half must be above 0.
- Confirm: The main measure's mean short-signed unusual move is positive with t ≥ 2, and the supporting check is positive.
- Reject: The mean short-signed unusual move is negative with t ≤ -2, meaning the coin rebounds after breaks of much-tested lows.
- Inconclusive: Any t between -2 and 2, or a confirming main measure with a failed check. Fewer than 30 cases on distinct days is also inconclusive.
