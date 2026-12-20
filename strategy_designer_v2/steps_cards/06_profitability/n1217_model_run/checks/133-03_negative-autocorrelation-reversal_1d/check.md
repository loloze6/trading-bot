---
backtest: 133-03_negative-autocorrelation-reversal_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6133 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.543 | above 0 | no |
| Lowest Sharpe, one window left out | -0.7621 | above 0 | no |
| Calmar | -0.2192 | above 0.75 | no |
| Trades per day | 0.5148 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.572 % |
| Yearly return | -20.6 % (over 10.59 years) |
| Days in a position | 64 % of the days of the regime |
| Mean daily return, on days in a position | -7.86 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 251 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03_negative-autocorrelation-reversal_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
