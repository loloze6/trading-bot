---
backtest: 093-01_rising-wide-bar-continuation_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.269 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.02089 | above 0 | no |
| Mean daily return, on days in a position | 0.002312 | at least 0.0005 | yes |
| Lowest Sharpe, one window left out | 1.051 | above 0 | yes |
| Calmar | 1.144 | above 0.75 | yes |
| Trades per day | 1.273 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.635 % |
| Yearly return | +41.6 % (over 9.93 years) |
| Days in a position | 47 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/093-01_rising-wide-bar-continuation_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
