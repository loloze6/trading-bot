---
backtest: 133-04_heavy-volume-lower-sweep-reversal_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.118 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.035 | above 0 | no |
| Lowest Sharpe, one window left out | -1.308 | above 0 | no |
| Calmar | -0.2109 | above 0.75 | no |
| Trades per day | 0.7554 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.911 % |
| Yearly return | -18.9 % (over 10.59 years) |
| Days in a position | 54 % of the days of the regime |
| Mean daily return, on days in a position | -9.85 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-04_heavy-volume-lower-sweep-reversal_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
