---
backtest: 133-01_large-trade-move-continues_1d
data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1074 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.772 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4204 | above 0 | no |
| Calmar | -0.04214 | above 0.75 | no |
| Trades per day | 0.02037 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.576 % |
| Yearly return | -1.7 % (over 9.27 years) |
| Days in a position | 7 % of the days of the regime |
| Mean daily return, on days in a position | -4.93 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 219 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-01_large-trade-move-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
