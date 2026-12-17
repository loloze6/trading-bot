---
backtest: 136-01.g1.e1_choppy-agitated-next-day-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9754 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2178 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6863 | above 0 | yes |
| Calmar | 0.7088 | above 0.75 | no |
| Trades per day | 0.4091 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.092 % |
| Yearly return | +36.3 % (over 3.1 years) |
| Days in a position | 71 % of the days of the regime |
| Mean daily return, on days in a position | 15.03 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 94 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.g1.e1_choppy-agitated-next-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
