---
idea: 114-04_many-down-days-continue
brief: 114_smooth-drift-continues-jumps-do-not
data-instruments: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the 28-day return is negative, and many of the past 28 days closed down -> adapted: the negative 28-day return is a regime condition, and inside it the down-day count is graded.
- Comparison: the loss comes from many small down days rather than a few big ones -> kept: the share of the 28-day summed losses not carried by its 3 largest down days.
- Outcome: the coin falls over the next 14 days -> kept: a short position held 14 bars, larger when the fall is spread more evenly and over more down days.
- Verdict transfer: yes: the config holds a position only on falling 28-day windows, sized by the idea's two stated strengths, and is judged on the next 14 days.
Forecast: The regime detector reads the 28-day percent return (`PriceEvolutionOnPeriodComponent`, 28). On any bar where it is below 0, the bar goes to `mean_reversion`. On every other bar the regime is `unknown`, which is null, so the book is flat outside a falling 28-day window. Inside the regime the forecast is the equal-weight mean of two components: - Loss spread: `LossShareBeyondLargestComponent` (period 28, k 3) is negative over a net fall. Its size is 1 minus the share of the window's losses carried by its 3 largest down days. It is standardised over 60 bars and clipped at a maximum of 0. - Down-day share: `UpBarShareOfRiseComponent` (period 28, gate "none", form "centred") is the share of up closes minus 0.5. It is standardised over 60 bars, then negated, so that a larger share of down closes gives a more negative value, and clipped at a maximum of 0. The forecast is never positive. It is 0 outside the regime, and it is 0 inside it only when the loss sits in at most 3 down days and fewer than half the days closed down. It grows more negative as the loss spreads over more small down days and as more of the 28 days close down. It is capped at -20.
Config: 114-04_many-down-days-continue_1d_config.json
Criterion:
- Horizon: 14 bars
- Main measure: Use the grid of bars at positions 0, 14, 28, ... of each window. Keep the grid bars where the forecast is below 0. On each, take minus (the coin's 14-bar return from that close, minus the coin's mean 14-bar return over all its windows). Average these. Compute t with the cases of one day summed together.
- Supporting check: On the same cases, the weighted-least-squares slope of that excess short return on the absolute forecast is above 0, the gain growing with the position's size.
- Confirm: The mean excess short return is above 0 with t ≥ 2, and the slope check is above 0.
- Reject: The mean excess short return is below 0 with t ≤ -2, meaning the coin rose more than its usual drift after a smooth fall.
- Inconclusive: The result neither confirms nor rejects when t lies between -2 and 2, or when t ≥ 2 but the slope is not above 0. Fewer than 30 distinct days with a case is also inconclusive, whatever t is.
