---
backtest: 133-01_expensive-leverage-fall-continues_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, GRT, CRV, TRX, ETH, XMR, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, GRTUSD, CRVUSD, TRXUSD, ETHUSD, XMRUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.9525 | above 0 | no |
| Lowest Sharpe, one window left out | 0 | above 0 | no |
| Calmar | 0 | above 0.75 | no |
| Trades per day | 0 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.000 % |
| Yearly return | +0.0 % (over 9.59 years) |
| Days in a position | 0 % of the days of the regime |
| Mean daily return, on days in a position | 0.00 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 259 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar; Trades per day
Record: `steps_cards/04_backtest/n1218_lending_rate_run/backtests/133-01_expensive-leverage-fall-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
