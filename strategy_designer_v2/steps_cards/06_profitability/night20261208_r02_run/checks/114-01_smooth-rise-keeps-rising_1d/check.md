---
backtest: 114-01_smooth-rise-keeps-rising_1d
data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8356 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1287 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6932 | above 0 | yes |
| Calmar | 0.6175 | above 0.75 | no |
| Trades per day | 0.2083 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.391 % |
| Yearly return | +32.3 % (over 10.59 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 10.60 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 269 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01_smooth-rise-keeps-rising_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
