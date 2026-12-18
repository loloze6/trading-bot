---
backtest: 133-03.a1_yield-rise-catch-up-all-coins_1d
data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.03504 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.9462 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2205 | above 0 | no |
| Calmar | -0.02041 | above 0.75 | no |
| Trades per day | 0.006963 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.494 % |
| Yearly return | -0.8 % (over 10.26 years) |
| Days in a position | 6 % of the days of the regime |
| Mean daily return, on days in a position | -1.54 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 243 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar; Trades per day
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-03.a1_yield-rise-catch-up-all-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
