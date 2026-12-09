---
backtest: 114-01.b1.b1_smooth-rise-in-rising-markets_1d
data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.449 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4596 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.329 | above 0 | yes |
| Calmar | 1.445 | above 0.75 | yes |
| Trades per day | 0.1284 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.402 % |
| Yearly return | +74.8 % (over 8.22 years) |
| Days in a position | 73 % of the days of the regime |
| Mean daily return, on days in a position | 25.10 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 222 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.b1_smooth-rise-in-rising-markets_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
