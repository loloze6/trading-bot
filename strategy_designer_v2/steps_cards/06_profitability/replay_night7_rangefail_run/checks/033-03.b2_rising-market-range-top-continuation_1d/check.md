---
backtest: 033-03.b2_rising-market-range-top-continuation_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.037 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4756 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.913 | above 0 | yes |
| Calmar | 1.051 | above 0.75 | yes |
| Trades per day | 0.4935 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.983 % |
| Yearly return | +38.0 % (over 5.28 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 10.82 bps |
| Days of the regime | 36 % of the coins' days |
| Periods of the regime | 136 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/033-03.b2_rising-market-range-top-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
