---
backtest: 136-01_choppy-market-fall-rebound_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8297 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.007916 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7345 | above 0 | yes |
| Calmar | 0.827 | above 0.75 | yes |
| Trades per day | 0.5108 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.461 % |
| Yearly return | +32.5 % (over 7.67 years) |
| Days in a position | 79 % of the days of the regime |
| Mean daily return, on days in a position | 13.54 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01_choppy-market-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
