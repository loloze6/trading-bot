---
backtest: 140-01.b1_heavy-volume-up-bar-more-coins_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8992 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.01817 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7708 | above 0 | yes |
| Calmar | 0.6616 | above 0.75 | no |
| Trades per day | 0.4697 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.330 % |
| Yearly return | +21.8 % (over 10.59 years) |
| Days in a position | 44 % of the days of the regime |
| Mean daily return, on days in a position | 14.37 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/140-01.b1_heavy-volume-up-bar-more-coins_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
