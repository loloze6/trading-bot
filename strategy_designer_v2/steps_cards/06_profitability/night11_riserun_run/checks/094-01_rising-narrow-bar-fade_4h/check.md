---
backtest: 094-01_rising-narrow-bar-fade_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.25 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.54 | above 0 | no |
| Mean daily return, on days in a position | -0.00135 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -1.371 | above 0 | no |
| Calmar | -0.2256 | above 0.75 | no |
| Trades per day | 0.7346 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.884 % |
| Yearly return | -20.2 % (over 9.93 years) |
| Days in a position | 43 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/094-01_rising-narrow-bar-fade_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
