---
backtest: 087-01_agitated-rise-scaled-burst-continues_1d
data: LTC, ETH, XMR, INJ, GRT, DOGE, XRP, TRX as LTCUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, XRPUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9006 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2135 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6761 | above 0 | yes |
| Calmar | 0.9789 | above 0.75 | yes |
| Trades per day | 0.08845 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.985 % |
| Yearly return | +32.0 % (over 3.93 years) |
| Days in a position | 24 % of the days of the regime |
| Mean daily return, on days in a position | 39.34 bps |
| Days of the regime | 17 % of the coins' days |
| Periods of the regime | 73 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/replay_night10_riseagilong_run/backtests/087-01_agitated-rise-scaled-burst-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
