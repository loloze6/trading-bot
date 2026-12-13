---
idea: 122-03_near-cost-basis-weekly-fall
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
- Situation: a falling, agitated market, with the close below its 60-day volume-weighted average price and coming back up toward it -> kept: the regime is added by code, and nearness below a close-based 60-day VWAP is graded.
- Comparison: closes nearer the VWAP against closes farther below it -> kept: the forecast grows with nearness, so the comparison is across forecast sizes.
- Outcome: the coin falls more over the next 7 days -> kept: short, held 7 bars, judged against holding the coin.
- Verdict transfer: yes: the forecast is the idea's own nearness, inside its regime, on its side and over its horizon.
Forecast: The forecast is one component, `VwapBelowProximityComponent` with period 60. The VWAP is the volume-weighted average of the last 60 daily closes. When the close is below the VWAP, the component gives 1/(1+D), where D is the percent gap below the VWAP. When the close is at or above the VWAP, it gives 0. The value is standardised against its own past 60 values and then negated. The forecast is never positive. It grows more negative, meaning a larger short, the closer a close below the VWAP comes back up to it. It is 0 at or above the VWAP, where no holder is underwater. The regime code keeps the book flat outside falling agitated.
Config: 122-03_near-cost-basis-weekly-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: The cases sit on a non-overlapping 7-bar grid in each window, on bars in the regime with a non-zero forecast. On those cases, regress the coin's 7-day forward return, minus its mean 7-day return over all windows, on the forecast. Report the slope's t. A positive slope means a more negative forecast is followed by a larger fall than holding.
- Supporting check: The mean unusual move of the cases, in the signal's direction (short), is above 0.
- Confirm: The slope's t is 2 or more, the supporting check passes, and there are at least 30 independent cases.
- Reject: The slope's t is -2 or less, meaning nearness to the VWAP is followed by relative rises, with at least 30 cases.
- Inconclusive: A slope t between -2 and 2, a confirming slope whose check fails, or fewer than 30 independent cases.
