---
backtest: 127-03_early-rise-volume-spell-continues_1d
data: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, XMRUSD, ATOMUSD, TRXUSD, ETHUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.165 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.0474 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9154 | above 0 | yes |
| Calmar | 0.9252 | above 0.75 | yes |
| Trades per day | 0.1982 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.249 % |
| Yearly return | +28.3 % (over 7.44 years) |
| Days in a position | 52 % of the days of the regime |
| Mean daily return, on days in a position | 14.75 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 214 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-03_early-rise-volume-spell-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
