---
backtest: 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.096 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1785 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9223 | above 0 | yes |
| Calmar | 0.5355 | above 0.75 | no |
| Trades per day | 0.333 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.904 % |
| Yearly return | +19.1 % (over 10.59 years) |
| Days in a position | 28 % of the days of the regime |
| Mean daily return, on days in a position | 18.84 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g1.b1_heavy-volume-deep-breakout-continues_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
