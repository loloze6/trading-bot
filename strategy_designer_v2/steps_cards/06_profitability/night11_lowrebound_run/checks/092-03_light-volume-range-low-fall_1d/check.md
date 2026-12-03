---
backtest: 092-03_light-volume-range-low-fall_1d
data: BCH, ADA, ZEC, CRV, FIL, DOGE, ATOM, INJ, GRT, ALGO, TRX, AAVE as BCHUSD, ADAUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ATOMUSD, INJUSD, GRTUSD, ALGOUSD, TRXUSD, AAVEUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1843 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.7917 | above 0 | no |
| Mean daily return, on days in a position | -0.000422 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | -0.3644 | above 0 | no |
| Calmar | -0.05485 | above 0.75 | no |
| Trades per day | 0.03174 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.391 % |
| Yearly return | -1.6 % (over 9.27 years) |
| Days in a position | 9 % of the coins' days |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/092-03_light-volume-range-low-fall_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
