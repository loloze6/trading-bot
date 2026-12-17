---
backtest: 134-02_burst-fall-rebounds_1h
data: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM as XRPUSD, ADAUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, BCHUSD, GRTUSD, CRVUSD, INJUSD, AVAXUSD, ATOMUSD; 1h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2287 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.967 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3419 | above 0 | no |
| Calmar | -0.1138 | above 0.75 | no |
| Trades per day | 0.4191 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.979 % |
| Yearly return | -5.9 % (over 9.27 years) |
| Days in a position | 45 % of the days of the regime |
| Mean daily return, on days in a position | -2.61 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 235 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/134-02_burst-fall-rebounds_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
