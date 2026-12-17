---
backtest: 136-01.d1_agitated-choppy-fall-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.105 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.08792 | above 0 | no |
| Lowest Sharpe, one window left out | 0.8451 | above 0 | yes |
| Calmar | 0.8507 | above 0.75 | yes |
| Trades per day | 0.4773 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.429 % |
| Yearly return | +49.9 % (over 3.1 years) |
| Days in a position | 77 % of the days of the regime |
| Mean daily return, on days in a position | 18.22 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 94 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.d1_agitated-choppy-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
