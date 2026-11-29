---
backtest: 092-01.e1.e2.e1_up-bar-count-continuation_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.603 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3128 | above 0 | yes |
| Mean daily return, on days in a position | 0.001756 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.475 | above 0 | yes |
| Calmar | 1.577 | above 0.75 | yes |
| Trades per day | 0.2494 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.103 % |
| Yearly return | +37.1 % (over 9.93 years) |
| Days in a position | 53 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1.e2.e1_up-bar-count-continuation_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
