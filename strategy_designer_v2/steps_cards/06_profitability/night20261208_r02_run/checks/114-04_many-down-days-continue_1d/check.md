---
backtest: 114-04_many-down-days-continue_1d
data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.8858 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.85 | above 0 | no |
| Lowest Sharpe, one window left out | -1.022 | above 0 | no |
| Calmar | -0.1608 | above 0.75 | no |
| Trades per day | 0.04852 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.746 % |
| Yearly return | -12.8 % (over 10.59 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | -5.08 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 269 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-04_many-down-days-continue_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
