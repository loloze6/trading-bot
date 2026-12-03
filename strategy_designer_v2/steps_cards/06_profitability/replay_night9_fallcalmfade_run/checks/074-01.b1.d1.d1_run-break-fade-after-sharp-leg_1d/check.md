---
backtest: 074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: falling
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.993 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.6151 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7954 | above 0 | yes |
| Calmar | 1.255 | above 0.75 | yes |
| Trades per day | 0.07321 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.693 % |
| Yearly return | +13.1 % (over 5.62 years) |
| Days in a position | 15 % of the days of the regime |
| Mean daily return, on days in a position | 24.55 bps |
| Days of the regime | 38 % of the coins' days |
| Periods of the regime | 126 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
