---
idea: 098-01_big-rise-high-close-giveback
brief: 098_rising-calm-strong-close-giveback
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 87c5186eb602
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, a day's rise large against the coin's usual daily move over 30 days, closing near its high -> adapted: the regime comes from the header; inside it, the rise in 30-day return standard deviations times the close's place in the day's range is graded, not thresholded.
- Comparison: the rise against the coin's usual daily move over the past 30 days -> kept
- Outcome: the price falls over the next two days, more after larger stretches -> kept
- Verdict transfer: yes: the forecast is the idea's own two features multiplied, shorted for the idea's two-day horizon inside its regime.
Forecast: One indicator, `FallCloseLocationComponent` with side "up", base "std", vol_period 30 and exclude_current 0. On each daily bar it equals the day's rise in 30-day standard deviations of daily returns, times (close − low) / (high − low). It is 0 on down or flat days. It grows with the size of the rise and as the close nears the day's high, and the two compound. It is standardised over its past 60 values (min_periods 20) and then negated. The forecast is therefore 0 on down days and more negative the more stretched the up day, with no long side. Outside rising calm, the regime added by the code holds the book flat.
Config: 098-01_big-rise-high-close-giveback_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: Use the bars on the non-overlapping 2-bar grid of each window where the forecast is below 0 (rising calm days). For each such bar, take the coin's 2-bar return minus its normal 2-bar drift (the mean over all windows), multiplied by the short size −forecast/10. The measure is the mean of these per-case gains, with its t (cases on the same day summed).
- Supporting check: Among those cases, take the third with the largest −forecast. Their mean 2-bar return minus drift must be below 0, so that the give-back sits at the strong-close end.
- Confirm: The main measure's t is 2 or more and the supporting check passes.
- Reject: The main measure's t is −2 or less, meaning stretched up days are followed by gains beyond drift.
- Inconclusive: A t between −2 and 2, or a confirming t with a failed check. Fewer than 30 independent cases is inconclusive whatever the t.
