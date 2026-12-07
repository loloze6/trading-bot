---
backtest: 107-02.e2.e1_steady-up-closes-twenty-days_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.068 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4456 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.774 | above 0 | yes |
| Calmar | 4.821 | above 0.75 | yes |
| Trades per day | 0.1115 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.594 % |
| Yearly return | +228.3 % (over 3.79 years) |
| Days in a position | 85 % of the days of the regime |
| Mean daily return, on days in a position | 45.57 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 115 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-02.e2.e1_steady-up-closes-twenty-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
