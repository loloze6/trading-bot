---
backtest: 114-01.b1.e2_agitated-smooth-rise-continues_1d
data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.121 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1986 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9713 | above 0 | yes |
| Calmar | 1.443 | above 0.75 | yes |
| Trades per day | 0.09432 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.163 % |
| Yearly return | +46.7 % (over 7.13 years) |
| Days in a position | 54 % of the days of the regime |
| Mean daily return, on days in a position | 23.70 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 182 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.e2_agitated-smooth-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
