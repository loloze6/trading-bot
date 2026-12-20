---
backtest: 134-02_large-down-day-next-rise_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5251 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4483 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4109 | above 0 | yes |
| Calmar | 0.2004 | above 0.75 | no |
| Trades per day | 0.3454 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.517 % |
| Yearly return | +11.6 % (over 10.59 years) |
| Days in a position | 60 % of the days of the regime |
| Mean daily return, on days in a position | 6.93 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 254 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-02_large-down-day-next-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
