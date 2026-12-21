---
backtest: 134-01.d1_rising-market-shock-next-day-premium_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7135 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3147 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5342 | above 0 | yes |
| Calmar | 0.5403 | above 0.75 | no |
| Trades per day | 0.1815 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.034 % |
| Yearly return | +12.9 % (over 8.19 years) |
| Days in a position | 44 % of the days of the regime |
| Mean daily return, on days in a position | 8.76 bps |
| Days of the regime | 34 % of the coins' days |
| Periods of the regime | 209 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-01.d1_rising-market-shock-next-day-premium_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
