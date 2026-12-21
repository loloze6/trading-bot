---
backtest: 133-03.g1.b1.d3_deep-agitated-choppy-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8506 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3426 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5636 | above 0 | yes |
| Calmar | 0.5677 | above 0.75 | no |
| Trades per day | 0.3616 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.169 % |
| Yearly return | +30.5 % (over 3.1 years) |
| Days in a position | 66 % of the days of the regime |
| Mean daily return, on days in a position | 14.53 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 94 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03.g1.b1.d3_deep-agitated-choppy-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
