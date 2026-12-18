---
backtest: 133-01.c2_laggard-rises-in-agitated-uptrend_1d
data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8511 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1325 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.608 | above 0 | yes |
| Calmar | 0.5462 | above 0.75 | no |
| Trades per day | 0.1573 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.499 % |
| Yearly return | +34.4 % (over 5.29 years) |
| Days in a position | 76 % of the days of the regime |
| Mean daily return, on days in a position | 14.59 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 116 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c2_laggard-rises-in-agitated-uptrend_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
