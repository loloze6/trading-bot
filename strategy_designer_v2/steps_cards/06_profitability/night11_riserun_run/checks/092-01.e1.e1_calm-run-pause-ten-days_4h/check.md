---
backtest: 092-01.e1.e1_calm-run-pause-ten-days_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.285 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2912 | above 0 | yes |
| Mean daily return, on days in a position | 0.004327 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.118 | above 0 | yes |
| Calmar | 1.26 | above 0.75 | yes |
| Trades per day | 0.04332 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.970 % |
| Yearly return | +51.2 % (over 9.93 years) |
| Days in a position | 31 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1.e1_calm-run-pause-ten-days_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
