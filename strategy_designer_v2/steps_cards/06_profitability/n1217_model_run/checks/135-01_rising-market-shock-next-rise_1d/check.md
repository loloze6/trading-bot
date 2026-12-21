---
backtest: 135-01_rising-market-shock-next-rise_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.131 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1032 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9552 | above 0 | yes |
| Calmar | 0.9139 | above 0.75 | yes |
| Trades per day | 0.5895 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.458 % |
| Yearly return | +31.9 % (over 8.19 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 8.70 bps |
| Days of the regime | 34 % of the coins' days |
| Periods of the regime | 209 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_model_run/backtests/135-01_rising-market-shock-next-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
