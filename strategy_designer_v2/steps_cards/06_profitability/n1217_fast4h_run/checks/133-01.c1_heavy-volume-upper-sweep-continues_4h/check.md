---
backtest: 133-01.c1_heavy-volume-upper-sweep-continues_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.0007399 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.9166 | above 0 | no |
| Lowest Sharpe, one window left out | -0.1225 | above 0 | no |
| Calmar | -0.02057 | above 0.75 | no |
| Trades per day | 0.771 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.839 % |
| Yearly return | -1.3 % (over 10.59 years) |
| Days in a position | 54 % of the days of the regime |
| Mean daily return, on days in a position | 0.01 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1_heavy-volume-upper-sweep-continues_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
