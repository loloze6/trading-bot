---
backtest: 133-01_fitted-autocorrelation-next-day-forecast_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.109 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.029 | above 0 | no |
| Lowest Sharpe, one window left out | -1.226 | above 0 | no |
| Calmar | -0.315 | above 0.75 | no |
| Trades per day | 0.7868 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.544 % |
| Yearly return | -31.0 % (over 10.59 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -9.05 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 244 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-01_fitted-autocorrelation-next-day-forecast_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
