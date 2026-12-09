---
backtest: 114-05.c1_calm-jumpy-rise-gives-back_1d
data: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC as BTCUSD, ATOMUSD, XMRUSD, AAVEUSD, FILUSD, DOGEUSD, CRVUSD, ZECUSD, GRTUSD, XRPUSD, TRXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.977 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.345 | above 0 | no |
| Lowest Sharpe, one window left out | -1.218 | above 0 | no |
| Calmar | -0.4626 | above 0.75 | no |
| Trades per day | 0.1001 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.605 % |
| Yearly return | -46.1 % (over 7.66 years) |
| Days in a position | 62 % of the days of the regime |
| Mean daily return, on days in a position | -21.36 bps |
| Days of the regime | 49 % of the coins' days |
| Periods of the regime | 230 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-05.c1_calm-jumpy-rise-gives-back_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
