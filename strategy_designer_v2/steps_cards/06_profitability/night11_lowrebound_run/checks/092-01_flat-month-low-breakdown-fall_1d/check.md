---
backtest: 092-01_flat-month-low-breakdown-fall_1d
data: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE as BCHUSD, ADAUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ATOMUSD, INJUSD, GRTUSD, ALGOUSD, TRXUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.08933 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.6968 | above 0 | no |
| Mean daily return, on days in a position | -3.626e-05 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.2481 | above 0 | no |
| Calmar | -0.03582 | above 0.75 | no |
| Trades per day | 0.08505 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.269 % |
| Yearly return | -0.6 % (over 9.27 years) |
| Days in a position | 35 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/092-01_flat-month-low-breakdown-fall_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
