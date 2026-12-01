---
backtest: 061-01.d2_rising-calm-up-day-continuation_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.316 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.204 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6927 | above 0 | yes |
| Calmar | 1.613 | above 0.75 | yes |
| Trades per day | 0.2995 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.140 % |
| Yearly return | +84.6 % (over 2.81 years) |
| Days in a position | 90 % of the days of the regime |
| Mean daily return, on days in a position | 23.91 bps |
| Days of the regime | 14 % of the coins' days |
| Periods of the regime | 78 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/backtests/061-01.d2_rising-calm-up-day-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
