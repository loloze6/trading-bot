---
backtest: 107-02.e2.e1.e1_calm-rise-path-efficiency_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.866 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2436 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.563 | above 0 | yes |
| Calmar | 2.737 | above 0.75 | yes |
| Trades per day | 0.2145 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.038 % |
| Yearly return | +149.5 % (over 3.79 years) |
| Days in a position | 75 % of the days of the regime |
| Mean daily return, on days in a position | 39.69 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 115 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-02.e2.e1.e1_calm-rise-path-efficiency_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
