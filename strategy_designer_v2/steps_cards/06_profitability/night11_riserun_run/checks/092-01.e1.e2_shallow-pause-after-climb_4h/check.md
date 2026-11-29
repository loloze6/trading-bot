---
backtest: 092-01.e1.e2_shallow-pause-after-climb_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.274 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2799 | above 0 | yes |
| Mean daily return, on days in a position | 0.003297 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.127 | above 0 | yes |
| Calmar | 1.098 | above 0.75 | yes |
| Trades per day | 0.08369 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.092 % |
| Yearly return | +27.7 % (over 9.93 years) |
| Days in a position | 22 % of the coins' days |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1.e2_shallow-pause-after-climb_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
