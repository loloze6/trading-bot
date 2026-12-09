---
backtest: 114-06.c1.b1_steady-deep-fall-more-coins_1d
data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.078 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.042 | above 0 | no |
| Lowest Sharpe, one window left out | -1.215 | above 0 | no |
| Calmar | -0.3706 | above 0.75 | no |
| Trades per day | 0.0862 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.899 % |
| Yearly return | -36.9 % (over 10.59 years) |
| Days in a position | 82 % of the days of the regime |
| Mean daily return, on days in a position | -13.02 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 269 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-06.c1.b1_steady-deep-fall-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
