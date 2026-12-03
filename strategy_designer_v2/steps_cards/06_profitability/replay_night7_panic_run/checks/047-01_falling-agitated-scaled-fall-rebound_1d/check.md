---
backtest: 047-01_falling-agitated-scaled-fall-rebound_1d
data: BTC, ETH, LTC, XMR, XRP, ZEC as BTCUSD, ETHUSD, LTCUSD, XMRUSD, XRPUSD, ZECUSD; 1d bars; folds A, B, C, D
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.321 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2597 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.05 | above 0 | yes |
| Calmar | 2.016 | above 0.75 | yes |
| Trades per day | 0.493 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.650 % |
| Yearly return | +44.3 % (over 2.28 years) |
| Days in a position | 82 % of the days of the regime |
| Mean daily return, on days in a position | 13.87 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 55 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night7_panic_run/backtests/047-01_falling-agitated-scaled-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
