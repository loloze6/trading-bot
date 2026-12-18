---
backtest: 133-01_two-year-yield-rise-fall_1d
data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3807 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3434 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2712 | above 0 | yes |
| Calmar | 0.07877 | above 0.75 | no |
| Trades per day | 0.1601 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.540 % |
| Yearly return | +6.7 % (over 9.27 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 5.08 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 211 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-01_two-year-yield-rise-fall_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
