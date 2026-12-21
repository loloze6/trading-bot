---
backtest: 133-03.g1.b1_choppy-fall-rebound-more-coins_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.718 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1196 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6062 | above 0 | yes |
| Calmar | 0.4261 | above 0.75 | no |
| Trades per day | 0.3959 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.087 % |
| Yearly return | +23.1 % (over 7.67 years) |
| Days in a position | 70 % of the days of the regime |
| Mean daily return, on days in a position | 11.17 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03.g1.b1_choppy-fall-rebound-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
