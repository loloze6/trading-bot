---
backtest: 114-01.b1_smooth-rise-more-coins_1d
data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.221 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2568 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.07 | above 0 | yes |
| Calmar | 0.919 | above 0.75 | yes |
| Trades per day | 0.09301 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.150 % |
| Yearly return | +52.2 % (over 10.59 years) |
| Days in a position | 55 % of the days of the regime |
| Mean daily return, on days in a position | 24.92 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 269 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1_smooth-rise-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
