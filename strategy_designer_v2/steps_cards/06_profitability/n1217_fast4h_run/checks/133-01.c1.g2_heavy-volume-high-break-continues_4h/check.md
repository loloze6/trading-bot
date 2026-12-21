---
backtest: 133-01.c1.g2_heavy-volume-high-break-continues_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7791 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1383 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6185 | above 0 | yes |
| Calmar | 0.2552 | above 0.75 | no |
| Trades per day | 0.682 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.030 % |
| Yearly return | +14.4 % (over 10.59 years) |
| Days in a position | 48 % of the days of the regime |
| Mean daily return, on days in a position | 8.70 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g2_heavy-volume-high-break-continues_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
