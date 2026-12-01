---
backtest: 058-03.e1_calm-rise-stretch-ten-days_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.865 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.7526 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.391 | above 0 | yes |
| Calmar | 3.741 | above 0.75 | yes |
| Trades per day | 0.2001 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.543 % |
| Yearly return | +120.8 % (over 2.81 years) |
| Days in a position | 76 % of the days of the regime |
| Mean daily return, on days in a position | 32.46 bps |
| Days of the regime | 14 % of the coins' days |
| Periods of the regime | 78 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/backtests/058-03.e1_calm-rise-stretch-ten-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
