---
idea: 048-01_falling-agitated-wide-rise-giveback
brief: 048_falling-agitated-wide-rise-giveback
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a day's rise times its wide range -> kept (regime added by code; the rise times range product computed as stated, zero on non-up days)
- Comparison: the rise against the 30-day daily swing, the range against the 30-day usual range -> kept
- Outcome: the coin falls over the next day, more as the product grows -> kept
- Verdict transfer: yes: the forecast is the idea's product, measured as stated inside its regime, and is bet short over its one-day horizon.
Forecast: The forecast uses one component, `ScaledFallRangeMultipleComponent`, with period 1, lag 0, window 30, scale "std" and side "up". On a day that closed up, it is the day's rise in 30-day return standard deviations times the day's high-low range over its 30-day mean range. On a day that did not close up it is 0. The value is standardised against its own past 60 values (target 10, cap 20) and then negated. The forecast is therefore 0 on down and flat days and short on up days. The short grows with the rise and the range together. It is never long. Outside the falling agitated regime the book holds nothing.
Config: 048-01_falling-agitated-wide-rise-giveback_1d_config.json
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: A case is a bar in the regime with a forecast below 0. For each case, take the position held after the bar times the coin's next-day return minus the coin's mean daily return over all windows. The measure is the mean of this value over the cases, with its t; the cases of one day are summed into one value.
- Supporting check: Over the cases, regress the coin's next-day return minus its mean daily return on |forecast|. The slope must be negative.
- Confirm: The main measure's t is 2 or more and the supporting slope is below 0.
- Reject: The main measure's t is -2 or less, meaning the short loses against the coin's drift after large, wide up days.
- Inconclusive: Any main t between -2 and 2 is inconclusive, as is a main t of 2 or more with a slope of 0 or above. At least 30 case days across all coins and windows are needed; with fewer, the result is inconclusive.
