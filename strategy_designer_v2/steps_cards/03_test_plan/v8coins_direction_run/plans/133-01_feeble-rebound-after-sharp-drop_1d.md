---
idea: 133-01_feeble-rebound-after-sharp-drop
brief: 133_rising-agitated-feeble-rebound-fails
data-instruments: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a sharp one-day fall, then the share of it recovered by the close two days later -> adapted: the sharp fall (bar t-2) is a regime condition of at least 2 usual moves down; the recovered share is graded as the close's place between the pre-fall close and the post-fall low of the last 4 closes.
- Comparison: the smaller the recovered share, the larger the fall -> kept: the forecast grows as the recovered share shrinks.
- Outcome: the coin falls over the next five days -> kept: a short held 5 bars.
- Verdict transfer: yes: the forecast is short only after a sharp fall in a rising, agitated market, and sized by how little of the fall the close has won back.
Forecast: The forecast is computed only on a bar whose bar two days earlier fell by at least 2 usual daily moves. A usual move is the standard deviation of the 20 one-day returns ending at that bar. On every other bar it is 0, and the brief's rising agitated regime is added by code. Inside that situation the forecast is the equal-weight mean of two standardised parts. The first is the fall's own size in usual moves: very negative, near -20 after a 2-move fall. The second is the close's position in the range of the last 4 closes, Donchian(4, closes). In this situation that range runs from the post-fall low to the pre-fall close, so the position is 2 x share - 1, about -20 at no recovery and +20 at full recovery. The sum is about -20 + 20 x share: fully short (-20) when nothing is recovered, about -10 at half recovered, and near 0 when the fall is fully regained. So the short grows continuously as the rebound weakens.
Config: 133-01_feeble-rebound-after-sharp-drop_1d_config.json
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: On each case (a bar where the forecast makes a new short bet), take the coin's 5-bar return from that close minus the coin's mean 5-bar return over all windows (holding), signed for a short. Average it weighted by the size of the forecast, with the t computed with cases on the same day taken together.
- Supporting check: Across the cases, regress the short-signed excess 5-bar return on the recovered share, read as (`rebound_share` raw / 20 + 1) / 2. The slope must be negative, with t <= -1.5: the weaker the rebound, the larger the fall.
- Confirm: The forecast-weighted mean short-signed excess return is above 0 with t >= 2, and the supporting check passes.
- Reject: The forecast-weighted mean short-signed excess return is below 0 with t <= -2: after feeble rebounds the coin rises against its normal drift.
- Inconclusive: Any t between -2 and 2, or a main t >= 2 with the check failing, or fewer than 30 cases (case days) across all coins and windows.
