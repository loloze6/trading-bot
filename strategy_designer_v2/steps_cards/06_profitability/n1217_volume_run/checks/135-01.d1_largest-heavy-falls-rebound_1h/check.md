---
backtest: 135-01.d1_largest-heavy-falls-rebound_1h
data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3632 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3751 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2483 | above 0 | yes |
| Calmar | 0.1371 | above 0.75 | no |
| Trades per day | 0.7306 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.802 % |
| Yearly return | +6.6 % (over 9.27 years) |
| Days in a position | 63 % of the days of the regime |
| Mean daily return, on days in a position | 5.46 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 235 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01.d1_largest-heavy-falls-rebound_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
