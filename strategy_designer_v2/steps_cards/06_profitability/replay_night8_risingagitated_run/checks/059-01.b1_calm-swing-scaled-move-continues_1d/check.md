---
backtest: 059-01.b1_calm-swing-scaled-move-continues_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9459 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5726 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7117 | above 0 | yes |
| Calmar | 0.8376 | above 0.75 | yes |
| Trades per day | 0.4467 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.546 % |
| Yearly return | +41.3 % (over 5.98 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 13.06 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 131 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/backtests/059-01.b1_calm-swing-scaled-move-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
