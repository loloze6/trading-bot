---
backtest: 092-01.e1.e1.e1_long-run-pause-continues_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.47 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1803 | above 0 | yes |
| Mean daily return, on days in a position | 0.002465 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.356 | above 0 | yes |
| Calmar | 1.192 | above 0.75 | yes |
| Trades per day | 0.1332 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.903 % |
| Yearly return | +27.0 % (over 9.93 years) |
| Days in a position | 28 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1.e1.e1_long-run-pause-continues_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
