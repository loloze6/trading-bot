---
backtest: 070-01.g1_calm-decline-long-run-break_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: falling calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.149 | above 0 | yes |
| Sharpe minus holding's Sharpe | 1.141 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8868 | above 0 | yes |
| Calmar | 1.273 | above 0.75 | yes |
| Trades per day | 0.1282 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.300 % |
| Yearly return | +29.0 % (over 3.84 years) |
| Days in a position | 26 % of the days of the regime |
| Mean daily return, on days in a position | 30.52 bps |
| Days of the regime | 22 % of the coins' days |
| Periods of the regime | 84 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/070-01.g1_calm-decline-long-run-break_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
