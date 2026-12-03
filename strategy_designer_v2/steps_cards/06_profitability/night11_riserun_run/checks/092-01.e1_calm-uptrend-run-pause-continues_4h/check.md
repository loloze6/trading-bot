---
backtest: 092-01.e1_calm-uptrend-run-pause-continues_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.332 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3383 | above 0 | yes |
| Mean daily return, on days in a position | 0.00498 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.176 | above 0 | yes |
| Calmar | 1.168 | above 0.75 | yes |
| Trades per day | 0.04287 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.687 % |
| Yearly return | +46.0 % (over 9.93 years) |
| Days in a position | 24 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1_calm-uptrend-run-pause-continues_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
