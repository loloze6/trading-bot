---
backtest: 114-01.b1.e2.e1_agitated-fall-keeps-falling_1d
data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.7251 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.648 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8949 | above 0 | no |
| Calmar | -0.3041 | above 0.75 | no |
| Trades per day | 0.08588 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.837 % |
| Yearly return | -27.4 % (over 7.13 years) |
| Days in a position | 73 % of the days of the regime |
| Mean daily return, on days in a position | -9.61 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 182 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.e2.e1_agitated-fall-keeps-falling_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
