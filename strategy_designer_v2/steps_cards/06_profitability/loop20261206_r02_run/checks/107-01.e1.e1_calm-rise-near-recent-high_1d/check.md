---
backtest: 107-01.e1.e1_calm-rise-near-recent-high_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.09 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.467 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.82 | above 0 | yes |
| Calmar | 4.472 | above 0.75 | yes |
| Trades per day | 0.2375 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.520 % |
| Yearly return | +226.5 % (over 3.79 years) |
| Days in a position | 91 % of the days of the regime |
| Mean daily return, on days in a position | 42.51 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 115 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-01.e1.e1_calm-rise-near-recent-high_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
