---
backtest: 133-03.g1.b1.d2_deep-choppy-fall-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6579 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1797 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5497 | above 0 | yes |
| Calmar | 0.3724 | above 0.75 | no |
| Trades per day | 0.3524 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.146 % |
| Yearly return | +20.5 % (over 7.67 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | 11.10 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03.g1.b1.d2_deep-choppy-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
