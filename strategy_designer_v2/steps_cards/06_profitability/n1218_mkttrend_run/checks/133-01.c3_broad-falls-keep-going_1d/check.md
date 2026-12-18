---
backtest: 133-01.c3_broad-falls-keep-going_1d
data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6088 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.476 | above 0 | no |
| Lowest Sharpe, one window left out | -0.7137 | above 0 | no |
| Calmar | -0.2901 | above 0.75 | no |
| Trades per day | 0.3831 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.148 % |
| Yearly return | -28.3 % (over 10.59 years) |
| Days in a position | 81 % of the days of the regime |
| Mean daily return, on days in a position | -8.50 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 262 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c3_broad-falls-keep-going_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
