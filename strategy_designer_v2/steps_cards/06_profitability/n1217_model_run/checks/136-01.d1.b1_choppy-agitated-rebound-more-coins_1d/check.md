---
backtest: 136-01.d1.b1_choppy-agitated-rebound-more-coins_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.323 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1296 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.053 | above 0 | yes |
| Calmar | 1.145 | above 0.75 | yes |
| Trades per day | 0.5248 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.854 % |
| Yearly return | +50.1 % (over 3.1 years) |
| Days in a position | 78 % of the days of the regime |
| Mean daily return, on days in a position | 16.39 bps |
| Days of the regime | 7 % of the coins' days |
| Periods of the regime | 94 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.d1.b1_choppy-agitated-rebound-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
