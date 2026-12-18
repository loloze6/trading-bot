---
backtest: 133-01.c1.c1.g1_rising-market-broad-move-carries_1d
data: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC as BCHUSD, ALGOUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, LDOUSD, ZECUSD, GRTUSD, LTCUSD, TRXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1701 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.8763 | above 0 | no |
| Lowest Sharpe, one window left out | 0.08326 | above 0 | yes |
| Calmar | -0.03389 | above 0.75 | no |
| Trades per day | 0.6932 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.359 % |
| Yearly return | -2.5 % (over 8.03 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 2.11 bps |
| Days of the regime | 34 % of the coins' days |
| Periods of the regime | 211 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1.c1.g1_rising-market-broad-move-carries_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
