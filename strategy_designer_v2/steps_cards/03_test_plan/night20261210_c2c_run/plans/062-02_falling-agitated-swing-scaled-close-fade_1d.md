---
idea: 062-02_falling-agitated-swing-scaled-close-fade
brief: 062_falling-agitated-wide-high-close-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, the close sits above the day's midpoint, in 20-day return standard deviations -> kept (the regime from the header; the size is measured by `CloseOffMidRangeInUsualMovesComponent` with `vol_period` 20)
- Comparison: further above the midpoint versus less far (graded) -> kept
- Outcome: a larger fall over the next day -> kept (short only, 1-bar horizon)
- Verdict transfer: yes: the forecast is exactly the idea's measure, short in proportion to it, held one day inside the named regime.
Forecast: One component, `CloseOffMidRangeInUsualMovesComponent` with `vol_period` 20. It computes 2 × (close − midpoint of the day's high and low) / close, divided by the standard deviation of the last 20 daily returns. It grows the further the close sits above the midpoint and the wider the day is against its usual swing. It is standardised against its own past 60 values, then negated, then clipped at a maximum of 0. The forecast is therefore 0 when the close is at or below the midpoint. When the close is above it, the forecast is negative (short) and its size grows linearly with the scaled distance, up to −20. Code adds the falling-agitated regime, so the book is flat outside it.
Config: 062-02_falling-agitated-swing-scaled-close-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: Use every bar in the regime with forecast < 0. On each, take the coin's next-day return minus that coin's mean daily return over all windows, in the short direction. Weight it by |forecast|, sum per day across coins, and compute the t of the mean over days.
- Supporting check: Split the short bars at the median |forecast|. The mean short excess return of the larger half minus that of the smaller half must be above 0.
- Confirm: The main t is 2 or more and the larger-half minus smaller-half difference is above 0. At least 100 short bars are required.
- Reject: The main t is −2 or less, meaning high, wide closes are followed by next-day rises beyond the drift.
- Inconclusive: A main t between −2 and 2, or a t of 2 or more with the check failing. Fewer than 100 short bars in the regime is also inconclusive, whatever the t.
