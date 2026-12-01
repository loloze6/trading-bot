---
backtest: 045-01_rising-market-late-week-gain_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.185 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.624 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.033 | above 0 | yes |
| Calmar | 1.194 | above 0.75 | yes |
| Trades per day | 0.1395 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.049 % |
| Yearly return | +24.3 % (over 5.28 years) |
| Days in a position | 33 % of the days of the regime |
| Mean daily return, on days in a position | 19.73 bps |
| Days of the regime | 36 % of the coins' days |
| Periods of the regime | 136 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_panic_run/backtests/045-01_rising-market-late-week-gain_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
