---
backtest: 058-03_calm-rise-stretch-continuation_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.884 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.771 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.415 | above 0 | yes |
| Calmar | 4.586 | above 0.75 | yes |
| Trades per day | 0.2654 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.349 % |
| Yearly return | +111.4 % (over 2.81 years) |
| Days in a position | 65 % of the days of the regime |
| Mean daily return, on days in a position | 35.74 bps |
| Days of the regime | 14 % of the coins' days |
| Periods of the regime | 78 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/backtests/058-03_calm-rise-stretch-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
