---
backtest: 061-01.g1.d1.d2.d2_calm-large-breakout-continues_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.07 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.625 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.82 | above 0 | yes |
| Calmar | 1.278 | above 0.75 | yes |
| Trades per day | 0.1165 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.145 % |
| Yearly return | +42.8 % (over 3.07 years) |
| Days in a position | 34 % of the days of the regime |
| Mean daily return, on days in a position | 35.71 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/backtests/061-01.g1.d1.d2.d2_calm-large-breakout-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
