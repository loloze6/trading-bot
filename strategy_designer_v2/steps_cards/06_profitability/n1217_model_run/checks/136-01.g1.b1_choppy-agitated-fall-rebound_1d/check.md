---
backtest: 136-01.g1.b1_choppy-agitated-fall-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.207 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.01426 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.959 | above 0 | yes |
| Calmar | 0.9904 | above 0.75 | yes |
| Trades per day | 0.5328 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.358 % |
| Yearly return | +55.7 % (over 3.1 years) |
| Days in a position | 81 % of the days of the regime |
| Mean daily return, on days in a position | 18.36 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 94 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.g1.b1_choppy-agitated-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
