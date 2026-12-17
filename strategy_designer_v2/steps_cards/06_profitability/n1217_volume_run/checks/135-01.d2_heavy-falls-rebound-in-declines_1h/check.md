---
backtest: 135-01.d2_heavy-falls-rebound-in-declines_1h
data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7717 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.01633 | above 0 | no |
| Lowest Sharpe, one window left out | 0.3358 | above 0 | yes |
| Calmar | 1.259 | above 0.75 | yes |
| Trades per day | 1.08 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.121 % |
| Yearly return | +36.5 % (over 2.05 years) |
| Days in a position | 93 % of the days of the regime |
| Mean daily return, on days in a position | 13.63 bps |
| Days of the regime | 9 % of the coins' days |
| Periods of the regime | 79 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01.d2_heavy-falls-rebound-in-declines_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
