---
backtest: 138-01_choppy-fall-volume-compound-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.037 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1995 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9604 | above 0 | yes |
| Calmar | 1.254 | above 0.75 | yes |
| Trades per day | 0.429 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.719 % |
| Yearly return | +33.3 % (over 7.67 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | 13.89 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_model_run/backtests/138-01_choppy-fall-volume-compound-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
