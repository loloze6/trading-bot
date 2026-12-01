---
backtest: 074-01.b1.g2_calm-downtrend-relief-fade_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: falling calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.119 | above 0 | yes |
| Sharpe minus holding's Sharpe | 1.111 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8663 | above 0 | yes |
| Calmar | 1.215 | above 0.75 | yes |
| Trades per day | 0.1282 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.276 % |
| Yearly return | +27.6 % (over 3.84 years) |
| Days in a position | 26 % of the days of the regime |
| Mean daily return, on days in a position | 29.19 bps |
| Days of the regime | 22 % of the coins' days |
| Periods of the regime | 84 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/074-01.b1.g2_calm-downtrend-relief-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
