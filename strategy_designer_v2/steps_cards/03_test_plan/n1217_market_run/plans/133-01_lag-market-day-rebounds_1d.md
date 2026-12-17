---
idea: 133-01_lag-market-day-rebounds
brief: 133_market-gap-reverses
data-instruments: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 1505deb65340
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's one-day return falls short of the crypto market's average one-day move -> kept
- Comparison: the market's average one-day move -> kept
- Outcome: the coin rises over the next three days, more the further it fell behind -> kept
- Verdict transfer: yes: the forecast is the coin's one-day gap below the market, zero when the coin did not lag, and the test reads the three-day rise against the coin's normal drift.
Forecast: One component, `CoinAgainstMarketComponent` with period 1. It reads the coin's log move over the day minus the market's log move over the same day, taken from the `market_return` feed (the 25-coin average). The component is standardised against its own past 60 values (`min_periods` 20). It is then negated, so a coin that lagged the market reads positive. Finally it is clipped at 0. The forecast is 0 on every day the coin matched or beat the market. It is positive on every day the coin lagged, and grows linearly with the size of the lag, capped at +20. It is never negative, because the idea claims only a rise.
Config: 133-01_lag-market-day-rebounds_1d_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The cases are the forecast > 0 bars on a non-overlapping 3-bar grid in each window. For each case, take the coin's 3-day return from that bar's close minus the coin's mean 3-day return over all windows. Regress this excess return on the forecast and report the slope's t, with cases of one day summed together.
- Supporting check: The mean excess 3-day return over the same cases is above 0.
- Confirm: The slope's t is 2 or more and the mean excess return over the cases is above 0.
- Reject: The slope's t is -2 or less.
- Inconclusive: Anything else is inconclusive, including a slope t between -2 and 2, or a slope t of 2 or more with a mean excess return at or below 0. The test needs at least 100 grid cases with forecast > 0, falling on at least 100 distinct days.
