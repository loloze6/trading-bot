---
backtest: 133-01.c1.c1.b1_broad-rises-carry-on-wider_1d
data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8529 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.0144 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7242 | above 0 | yes |
| Calmar | 0.5339 | above 0.75 | no |
| Trades per day | 0.339 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.920 % |
| Yearly return | +28.2 % (over 10.59 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | 12.85 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 262 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1.c1.b1_broad-rises-carry-on-wider_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
