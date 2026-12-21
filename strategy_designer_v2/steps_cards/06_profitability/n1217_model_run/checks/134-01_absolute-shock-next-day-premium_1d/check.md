---
backtest: 134-01_absolute-shock-next-day-premium_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.98 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.006652 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8439 | above 0 | yes |
| Calmar | 0.7385 | above 0.75 | no |
| Trades per day | 0.5736 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.424 % |
| Yearly return | +25.8 % (over 10.59 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 7.32 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 254 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-01_absolute-shock-next-day-premium_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
