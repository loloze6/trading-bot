---
backtest: 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6963 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.986 | above 0 | no |
| Lowest Sharpe, one window left out | -0.9543 | above 0 | no |
| Calmar | -0.2227 | above 0.75 | no |
| Trades per day | 0.6995 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.309 % |
| Yearly return | -18.5 % (over 7.46 years) |
| Days in a position | 45 % of the days of the regime |
| Mean daily return, on days in a position | -10.52 bps |
| Days of the regime | 50 % of the coins' days |
| Periods of the regime | 213 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
