---
backtest: 058-03.g1_calm-downtrend-weekly-continuation_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: falling calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.914 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.9063 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7797 | above 0 | yes |
| Calmar | 0.8537 | above 0.75 | yes |
| Trades per day | 0.5504 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.489 % |
| Yearly return | +38.4 % (over 3.84 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 12.11 bps |
| Days of the regime | 22 % of the coins' days |
| Periods of the regime | 84 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night8_fallingcalm_run/backtests/058-03.g1_calm-downtrend-weekly-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
