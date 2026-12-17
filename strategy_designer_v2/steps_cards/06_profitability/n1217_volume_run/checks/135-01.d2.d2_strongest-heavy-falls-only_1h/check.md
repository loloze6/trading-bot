---
backtest: 135-01.d2.d2_strongest-heavy-falls-only_1h
data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8091 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.02104 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3613 | above 0 | yes |
| Calmar | 1.878 | above 0.75 | yes |
| Trades per day | 0.777 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.974 % |
| Yearly return | +38.7 % (over 2.05 years) |
| Days in a position | 65 % of the days of the regime |
| Mean daily return, on days in a position | 19.32 bps |
| Days of the regime | 9 % of the coins' days |
| Periods of the regime | 79 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01.d2.d2_strongest-heavy-falls-only_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
