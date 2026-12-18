---
backtest: 133-01.c1_agitated-market-yield-shift-40-days_1d
data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4116 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.306 | above 0 | no |
| Lowest Sharpe, one window left out | -0.5653 | above 0 | no |
| Calmar | -0.3148 | above 0.75 | no |
| Trades per day | 0.08885 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.776 % |
| Yearly return | -30.7 % (over 6.39 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -6.03 bps |
| Days of the regime | 34 % of the coins' days |
| Periods of the regime | 161 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-01.c1_agitated-market-yield-shift-40-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
