---
backtest: 135-01_heavy-volume-fall-rebounds_1h
data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.569 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1692 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4007 | above 0 | yes |
| Calmar | 0.306 | above 0.75 | no |
| Trades per day | 1.042 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.140 % |
| Yearly return | +15.8 % (over 9.27 years) |
| Days in a position | 93 % of the days of the regime |
| Mean daily return, on days in a position | 6.86 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 235 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01_heavy-volume-fall-rebounds_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
