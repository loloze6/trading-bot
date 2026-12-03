---
backtest: 060-02.d1.d2.d2_volume-dry-up-longer-hold_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: falling
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.03 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6525 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7701 | above 0 | yes |
| Calmar | 0.8614 | above 0.75 | yes |
| Trades per day | 0.08328 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.481 % |
| Yearly return | +28.7 % (over 5.62 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | 11.97 bps |
| Days of the regime | 38 % of the coins' days |
| Periods of the regime | 126 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_fallingcalm_run/backtests/060-02.d1.d2.d2_volume-dry-up-longer-hold_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
