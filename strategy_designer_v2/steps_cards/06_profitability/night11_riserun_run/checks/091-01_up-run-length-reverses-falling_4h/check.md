---
backtest: 091-01_up-run-length-reverses-falling_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.33 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.62 | above 0 | no |
| Mean daily return, on days in a position | -0.0007066 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.5493 | above 0 | no |
| Calmar | -0.1678 | above 0.75 | no |
| Trades per day | 0.09072 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.642 % |
| Yearly return | -14.2 % (over 9.93 years) |
| Days in a position | 40 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-01_up-run-length-reverses-falling_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
