---
backtest: 140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.288 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3707 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.152 | above 0 | yes |
| Calmar | 1.281 | above 0.75 | yes |
| Trades per day | 0.3768 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.296 % |
| Yearly return | +33.6 % (over 10.59 years) |
| Days in a position | 34 % of the days of the regime |
| Mean daily return, on days in a position | 25.54 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
