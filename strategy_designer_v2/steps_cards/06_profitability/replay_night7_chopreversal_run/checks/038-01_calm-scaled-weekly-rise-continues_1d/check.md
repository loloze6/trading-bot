---
backtest: 038-01_calm-scaled-weekly-rise-continues_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.016 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6425 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7928 | above 0 | yes |
| Calmar | 1.087 | above 0.75 | yes |
| Trades per day | 0.2662 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.998 % |
| Yearly return | +37.3 % (over 5.98 years) |
| Days in a position | 64 % of the days of the regime |
| Mean daily return, on days in a position | 16.64 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 131 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/backtests/038-01_calm-scaled-weekly-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
