---
backtest: 133-01_laggard-catches-broad-rise_1d
data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9829 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1155 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8282 | above 0 | yes |
| Calmar | 0.6347 | above 0.75 | no |
| Trades per day | 0.2319 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.567 % |
| Yearly return | +28.5 % (over 10.59 years) |
| Days in a position | 64 % of the days of the regime |
| Mean daily return, on days in a position | 12.69 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 262 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01_laggard-catches-broad-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
