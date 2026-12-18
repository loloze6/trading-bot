---
idea: 133-08_monthly-laggard-bought-back
brief: 133_relative-strength-carry-or-fade
data-instruments: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's 30-day return has fallen below the average 30-day return of the other coins -> kept: `CoinAgainstMarketComponent` (period 30) gives the coin's 30-day log move minus the market's; with no coin missing, that market average is 11/12 of the gap to the others, a constant factor that `standardise` removes; the book holds nothing while the coin is level with or ahead of the others.
- Comparison: the gap is wider, the rise is larger -> kept: the long position grows with the size of the gap.
- Outcome: the coin rises over the next 7 days -> kept: horizon 7 daily bars, judged against simply holding the coin.
- Verdict transfer: yes: the test bets on laggards in proportion to their gap, over 7 days, so a confirm or a reject speaks for the idea as written.
Forecast: The forecast is the coin's 30-day log move minus the run's market move summed over the same 30 days (`CoinAgainstMarketComponent`, period 30). It is standardised over its past 60 values (min_periods 20), then negated, then clipped at 0. It is positive only when the coin lags the market, and grows with the size of the lag: about +10 for a usual-sized lag, capped at +20. It is 0 when the coin is level with or ahead of the market. It is never negative, because the idea speaks only of laggards rising.
Config: 133-08_monthly-laggard-bought-back_1d_config.json
Criterion:
- Horizon: 7 bars
- Main measure: Take the non-overlapping 7-bar grid of each window. On each grid bar, compute the forecast (`post_pipeline_value`) divided by 10, times the coin's 7-day return minus that coin's mean 7-day return over all its windows. Report the mean of this product and its t, with the cases of one day summed together.
- Supporting check: On grid bars with forecast > 0, the mean 7-day excess return of the top third of forecasts minus that of the bottom third. The check passes if this difference is above 0.
- Confirm: The main measure is above 0 with a day-grouped t of 2 or more, and the supporting check passes.
- Reject: The main measure is below 0 with a day-grouped t of -2 or less.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a confirming main measure with a failed check. So is a result with fewer than 200 grid cases with forecast > 0, or with those cases falling on fewer than 100 distinct days.
