---
backtest: 133-01.c1_coins-follow-broad-common-moves_1d
data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1087 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.7587 | above 0 | no |
| Lowest Sharpe, one window left out | -0.03461 | above 0 | no |
| Calmar | -0.08869 | above 0.75 | no |
| Trades per day | 0.4676 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.725 % |
| Yearly return | -7.5 % (over 10.59 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 1.57 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 262 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1_coins-follow-broad-common-moves_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
