---
idea: 076-02_choppy-agitated-low-close-rebound
brief: 076_choppy-agitated-close-location-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, agitated market, a coin closes near the bottom of its day's high-low range, the closer to the low the stronger -> adapted: the header's regime confines the book; inside it the position is zero at or above the range's middle and grows linearly as the close nears the low.
- Comparison: the close's location against the same day's high and low -> kept
- Outcome: the price rises over the next day, more the closer the close was to the low -> kept
- Verdict transfer: yes: the forecast is long only on low closes in the named regime and grows toward the low, so its next-day gains answer the idea directly.
Forecast: The forecast uses one component, the close's position in the day's own high-low range (`DonchianBreakoutComponent`, period 1, source high_low). Its raw value is -1 at the day's high, 0 at the middle and +1 at the low once negated. It is standardised against its last 60 values (min 20), negated, then clipped at 0. The forecast is therefore 0 on any day that closes at or above the middle of its range. It is positive on days that close in the lower half, and it rises linearly toward the cap as the close nears the day's low. It is never negative, so the book is long only. Outside choppy agitated bars the regime the code adds keeps the book flat.
Config: 076-02_choppy-agitated-low-close-rebound_1d_config.json
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: On regime bars with forecast > 0, the next-day return minus the coin's mean daily return over all its windows. The t is taken with the cases of one day pooled (the unusual move as the workflow measures it).
- Supporting check: Grading. On the same bars, the excess next-day return of the cases above the median forecast minus that of the cases below it must have Welch t of 2 or more.
- Confirm: Both must hold: the mean excess return is positive with t ≥ 2, and the supporting check passes (t ≥ 2).
- Reject: The mean excess return is negative with t ≤ -2.
- Inconclusive: Any result with |t| < 2 on the main measure is inconclusive. A positive main measure with t ≥ 2 whose grading check fails is also inconclusive. At least 100 distinct days with a case are needed; fewer is inconclusive.
