---
backtest: 114-01_month-end-volume-lifts-start_1d
data: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO as BCHUSD, ATOMUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ETHUSD, ADAUSD, TRXUSD, GRTUSD, LDOUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3268 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5999 | above 0 | no |
| Lowest Sharpe, one window left out | 0.1145 | above 0 | yes |
| Calmar | 0.1449 | above 0.75 | no |
| Trades per day | 0.007576 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.113 % |
| Yearly return | +0.7 % (over 10.26 years) |
| Days in a position | 2 % of the days of the regime |
| Mean daily return, on days in a position | 10.47 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 232 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar; Trades per day
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-01_month-end-volume-lifts-start_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
