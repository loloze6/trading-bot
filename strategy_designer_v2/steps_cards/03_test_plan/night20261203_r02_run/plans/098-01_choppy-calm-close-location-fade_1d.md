---
idea: 098-01_choppy-calm-close-location-fade
brief: 098_choppy-calm-high-close-next-day-fade
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84986dbe897f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's close location within its day's low-to-high range, in a choppy calm market -> kept
- Comparison: higher closes in the range against lower ones (graded, the higher the larger) -> kept
- Outcome: the price falls over the next day, more after higher closes -> kept
- Verdict transfer: yes: the forecast is the idea's own close location, sized by it, held one day and judged on the next day's return.
Forecast: One component, `CloseLocationInRangeComponent` (`reference` "low"), reads (close − low) / (high − low) of the day just closed. It is 0 at the low and 1 at the high. It is standardised over its past 60 values, so a usual close location gives about 10, then negated. The forecast is therefore 0 for a close at the day's low and grows short steadily as the close sits higher in the range, reaching about −20 near the high when highs are unusual. It is never positive (short only). Step 3's code adds the choppy calm regime, so the book is flat outside it.
Config: 098-01_choppy-calm-close-location-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bars
- Main measure: On the regime bars (where `close_loc` is recorded), the mean of (−forecast / 10) × (−(next-day return − the coin's mean daily return over all windows)). This is the short's next-day gain in excess of holding, weighted by the size of the short. Its t is computed with the cases of one day summed into one.
- Supporting check: The short's mean excess next-day gain on the top third of regime bars by short size, minus that on the bottom third, is above 0.
- Confirm: The main measure has t ≥ 2 and the supporting check passes (the difference is above 0).
- Reject: The main measure has t ≤ −2: high closes are followed by rises beyond the drift.
- Inconclusive: Any t between −2 and 2, or t ≥ 2 with the check failing. The test needs at least 100 regime bars, falling on at least 60 distinct days, and at least 30 bars in each third; with fewer it is inconclusive.
