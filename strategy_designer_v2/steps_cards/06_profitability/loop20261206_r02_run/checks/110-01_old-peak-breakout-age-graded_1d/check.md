---
backtest: 110-01_old-peak-breakout-age-graded_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.226 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2479 | above 0 | no |
| Lowest Sharpe, one window left out | 0.9369 | above 0 | yes |
| Calmar | 1.222 | above 0.75 | yes |
| Trades per day | 0.01562 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.634 % |
| Yearly return | +63.3 % (over 3.62 years) |
| Days in a position | 20 % of the days of the regime |
| Mean daily return, on days in a position | 84.08 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 104 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-01_old-peak-breakout-age-graded_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
