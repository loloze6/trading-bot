---
backtest: 107-03.e2_straight-climb-continues_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.991 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3683 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.723 | above 0 | yes |
| Calmar | 4.268 | above 0.75 | yes |
| Trades per day | 0.4113 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.039 % |
| Yearly return | +169.2 % (over 3.79 years) |
| Days in a position | 93 % of the days of the regime |
| Mean daily return, on days in a position | 34.00 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 115 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-03.e2_straight-climb-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
