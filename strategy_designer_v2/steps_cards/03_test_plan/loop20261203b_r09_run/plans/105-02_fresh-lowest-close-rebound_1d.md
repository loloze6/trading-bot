---
idea: 105-02_fresh-lowest-close-rebound
brief: 105_falling-agitated-fresh-low-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: bb4aa76eb5fd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, agitated market, and the days since the coin's lowest close of the past 30 days -> kept: the regime line restricts the book to falling agitated bars, and `BarsSinceLowComponent` (period 30, source close) counts days since that low.
- Comparison: fewer days since the low against more days since it -> adapted: graded, so the position grows as the low gets fresher.
- Outcome: a larger rise over the next 5 days -> kept: the position is held 5 bars, and the 5-day return is judged against holding the coin.
- Verdict transfer: yes: the same quantity grades the same position over the same horizon, inside the same regime.
Forecast: Inside the falling, agitated regime only, the forecast is `BarsSinceLowComponent` (period 30, max_bars 30, source "close"). It reads 30 on the day of a fresh 30-day closing low and one less for each day after it, down to 1 for a 29-day-old low. It is standardised over its own past 60 values, so a typical reading is about +10. It is largest (up to +20) the day a fresh low prints and shrinks smoothly as the low ages. It is never negative, which keeps the book long-only, and it is 0 outside the regime.
Config: 105-02_fresh-lowest-close-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the regime bars on the non-overlapping 5-bar grid of each window. Each case is the coin's 5-day return minus that coin's mean 5-day return over all windows. The measure is Welch's t of the mean of these excess returns: the third of cases with the freshest low (highest `low_recency` raw value) minus the third with the oldest low.
- Supporting check: The fresh-low third's mean 5-day excess return over holding is above 0.
- Confirm: The fresh-minus-old difference has t ≥ 2, and the fresh-low third's mean excess return is above 0.
- Reject: The fresh-minus-old difference has t ≤ -2, meaning rises grow as the low ages.
- Inconclusive: A t between -2 and 2, or a t ≥ 2 while the fresh-low mean is at or below 0. The test needs at least 40 independent grid cases in each third; fewer is inconclusive.
