---
backtest: 107-01.e2_unusual-up-close-share_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.793 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1705 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.473 | above 0 | yes |
| Calmar | 2.335 | above 0.75 | yes |
| Trades per day | 0.1191 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.095 % |
| Yearly return | +143.3 % (over 3.79 years) |
| Days in a position | 76 % of the days of the regime |
| Mean daily return, on days in a position | 38.07 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 115 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-01.e2_unusual-up-close-share_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
