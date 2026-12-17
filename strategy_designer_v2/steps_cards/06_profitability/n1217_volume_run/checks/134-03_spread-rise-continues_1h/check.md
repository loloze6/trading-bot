---
backtest: 134-03_spread-rise-continues_1h
data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5729 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1653 | above 0 | no |
| Lowest Sharpe, one window left out | 0.3828 | above 0 | yes |
| Calmar | 0.2569 | above 0.75 | no |
| Trades per day | 0.7421 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.168 % |
| Yearly return | +16.5 % (over 9.27 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 6.63 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 235 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/134-03_spread-rise-continues_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
