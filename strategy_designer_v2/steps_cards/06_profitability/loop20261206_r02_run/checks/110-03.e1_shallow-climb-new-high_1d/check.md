---
backtest: 110-03.e1_shallow-climb-new-high_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.061 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5622 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7738 | above 0 | yes |
| Calmar | 0.9714 | above 0.75 | yes |
| Trades per day | 0.02173 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.439 % |
| Yearly return | +29.2 % (over 3.79 years) |
| Days in a position | 12 % of the days of the regime |
| Mean daily return, on days in a position | 66.56 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 115 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-03.e1_shallow-climb-new-high_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
