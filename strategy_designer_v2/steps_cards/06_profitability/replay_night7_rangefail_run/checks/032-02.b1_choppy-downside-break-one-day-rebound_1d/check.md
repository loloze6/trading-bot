---
backtest: 032-02.b1_choppy-downside-break-one-day-rebound_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: choppy
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.731 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1925 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6394 | above 0 | yes |
| Calmar | 1.299 | above 0.75 | yes |
| Trades per day | 0.02323 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.484 % |
| Yearly return | +6.6 % (over 5.71 years) |
| Days in a position | 4 % of the days of the regime |
| Mean daily return, on days in a position | 41.68 bps |
| Days of the regime | 26 % of the coins' days |
| Periods of the regime | 186 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/032-02.b1_choppy-downside-break-one-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
