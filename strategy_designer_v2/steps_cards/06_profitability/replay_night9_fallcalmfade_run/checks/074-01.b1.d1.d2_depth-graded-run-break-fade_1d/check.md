---
backtest: 074-01.b1.d1.d2_depth-graded-run-break-fade_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: falling
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8468 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4689 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6433 | above 0 | yes |
| Calmar | 0.8627 | above 0.75 | yes |
| Trades per day | 0.1216 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.908 % |
| Yearly return | +14.1 % (over 5.62 years) |
| Days in a position | 24 % of the days of the regime |
| Mean daily return, on days in a position | 16.51 bps |
| Days of the regime | 38 % of the coins' days |
| Periods of the regime | 126 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/074-01.b1.d1.d2_depth-graded-run-break-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
