---
backtest: 091-02.c1_up-run-gain-fades-in-a-day_4h
data: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ as BCHUSD, ETHUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, FILUSD, TRXUSD, BTCUSD, ADAUSD, ZECUSD, INJUSD; 4h bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.5292 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.819 | above 0 | no |
| Mean daily return, on days in a position | -0.001036 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.76 | above 0 | no |
| Calmar | -0.188 | above 0.75 | no |
| Trades per day | 0.5378 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.402 % |
| Yearly return | -16.3 % (over 9.93 years) |
| Days in a position | 37 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-02.c1_up-run-gain-fades-in-a-day_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
