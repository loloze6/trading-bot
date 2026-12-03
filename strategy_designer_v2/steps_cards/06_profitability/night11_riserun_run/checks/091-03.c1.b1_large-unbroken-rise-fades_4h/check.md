---
backtest: 091-03.c1.b1_large-unbroken-rise-fades_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.5257 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.816 | above 0 | no |
| Mean daily return, on days in a position | -0.000994 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.775 | above 0 | no |
| Calmar | -0.1784 | above 0.75 | no |
| Trades per day | 0.5174 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.316 % |
| Yearly return | -15.1 % (over 9.93 years) |
| Days in a position | 36 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-03.c1.b1_large-unbroken-rise-fades_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
