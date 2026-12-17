---
idea: 133-04_rank-jump-day-falls-back
brief: 133_market-gap-reverses
data-instruments: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b68eca8c56ec
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's place among the market's 25 large coins rises in one day -> kept: the share of the other market coins it outmoved over the bar (`coin_rank`, 1 bar, minus 0.5); a position exists only when that place is above the middle.
- Comparison: the more places gained that day, the larger the fall -> kept: the short is sized by how far the bar's place sits above the middle.
- Outcome: the coin falls over the next three days -> kept: short, held 3 daily bars.
- Verdict transfer: yes: the test measures the coin's place jump against the same 25-coin market, the same direction and the same 3-day horizon.
Forecast: The regime detector reads `CoinRankAmongCoinsComponent` over 1 bar. This is the coin's place among the market's coins by the day's move, from -0.5 (the weakest) to +0.5 (the strongest). Only bars where the coin's place rose above the middle (value > 0) are in the active regime. Every other bar is flat. Inside the regime, the same component is standardised against its own last 60 values and negated. The forecast is therefore short, near 0 just above the middle and larger the higher the coin ranked among the day's movers, capped at -20. It is never positive.
Config: 133-04_rank-jump-day-falls-back_1d_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The unusual move per case, in the short direction. A case is a bet of the forecast, read once per non-overlapping 3-bar grid cell. For each case: minus (the coin's 3-bar return from the signal bar's close, minus the coin's mean 3-bar return over all its windows). The measure is its mean and its t, with cases on the same day summed into one deviation.
- Supporting check: Split the cases at the median absolute forecast. The mean unusual move of the larger half minus that of the smaller half must be above 0.
- Confirm: The mean unusual move is positive with t ≥ 2, and the larger-forecast half shows a larger unusual move than the smaller half.
- Reject: The mean unusual move is negative with t ≤ -2, meaning the coin keeps rising after its place jumps.
- Inconclusive: The result is neither a confirm nor a reject in these cases: - t between -2 and 2; - t ≥ 2 but the larger-forecast half does not show the larger move; - fewer than 100 distinct days carrying cases.
