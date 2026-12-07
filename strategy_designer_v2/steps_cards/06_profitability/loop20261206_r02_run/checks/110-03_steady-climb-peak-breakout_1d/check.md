---
backtest: 110-03_steady-climb-peak-breakout_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.026 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4345 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.627 | above 0 | yes |
| Calmar | 4.721 | above 0.75 | yes |
| Trades per day | 0.01432 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.339 % |
| Yearly return | +62.8 % (over 3.52 years) |
| Days in a position | 16 % of the days of the regime |
| Mean daily return, on days in a position | 88.82 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 103 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-03_steady-climb-peak-breakout_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
