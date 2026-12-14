---
idea: 122-01_depth-below-mean-weekly-drift
brief: 122_falling-agitated-decline-spreads-over-week
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, agitated market, and a close below its 200-day mean -> kept: the header's regime holds it, and the depth below the 200-day SMA is measured in percent.
- Comparison: the further below the 200-day mean, the more the coin falls -> kept: the short position grows linearly with the depth.
- Outcome: the coin falls over the next 7 days -> kept: a short held for 7 bars.
- Verdict transfer: yes: the test bets exactly that deeper percent distances below the 200-day mean, inside the regime, bring larger 7-day falls.
Forecast: One component, the percent distance of the close from its 200-day simple mean, (close − SMA200) / SMA200 × 100. It is standardised against its own past 200 values, so a usual depth gives about −10. It is then clipped at 0, so the forecast is never long. The forecast is negative (short) whenever the close is below its 200-day mean, and its size grows linearly with how far below the close sits, up to the cap at −20. It is 0 at or above the mean. The regime line, added by code, keeps the book flat outside falling, agitated bars.
Config: 122-01_depth-below-mean-weekly-drift_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: The cases are in-regime bars with a negative forecast, on a non-overlapping 7-bar grid in each window, before costs. Each case's excess return is the coin's 7-day return minus the coin's mean 7-day return over all its windows. The measure is the slope of that excess return on the forecast, across the cases.
- Supporting check: The mean excess 7-day return of the cases, multiplied by the position's sign (short), is above 0.
- Confirm: The slope is positive with t ≥ 2: a more negative forecast (a deeper close) is followed by a lower excess return. The supporting check must also pass.
- Reject: The slope is negative with t ≤ −2: deeper closes are followed by higher excess returns.
- Inconclusive: Any slope with t between −2 and 2, or a confirming slope whose check fails. It is also inconclusive with fewer than 30 non-overlapping cases over all coins and windows.
