---
backtest: 136-01.g1.e2_convex-scaled-fall-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.225 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.03138 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9556 | above 0 | yes |
| Calmar | 1.252 | above 0.75 | yes |
| Trades per day | 0.3008 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.562 % |
| Yearly return | +37.9 % (over 3.1 years) |
| Days in a position | 50 % of the days of the regime |
| Mean daily return, on days in a position | 19.99 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 94 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.g1.e2_convex-scaled-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
