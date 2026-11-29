---
backtest: 091-01.c1.g1_brief-relief-run-fades_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2783 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.272 | above 0 | no |
| Mean daily return, on days in a position | -0.0003814 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.4178 | above 0 | no |
| Calmar | -0.08907 | above 0.75 | no |
| Trades per day | 0.04083 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.559 % |
| Yearly return | -3.5 % (over 9.93 years) |
| Days in a position | 21 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-01.c1.g1_brief-relief-run-fades_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
