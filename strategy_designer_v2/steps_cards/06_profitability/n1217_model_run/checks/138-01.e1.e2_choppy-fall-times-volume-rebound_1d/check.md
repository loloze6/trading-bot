---
backtest: 138-01.e1.e2_choppy-fall-times-volume-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8652 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.02756 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7368 | above 0 | yes |
| Calmar | 0.5996 | above 0.75 | no |
| Trades per day | 0.3221 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.375 % |
| Yearly return | +21.3 % (over 7.67 years) |
| Days in a position | 57 % of the days of the regime |
| Mean daily return, on days in a position | 10.97 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/138-01.e1.e2_choppy-fall-times-volume-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
