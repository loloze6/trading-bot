---
backtest: 077-01_choppy-calm-swing-rise-carries_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.312 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.8669 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.134 | above 0 | yes |
| Calmar | 1.863 | above 0.75 | yes |
| Trades per day | 0.09027 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.522 % |
| Yearly return | +68.2 % (over 3.07 years) |
| Days in a position | 36 % of the days of the regime |
| Mean daily return, on days in a position | 47.69 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/backtests/077-01_choppy-calm-swing-rise-carries_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
