---
backtest: 134-02.b1_agitated-deep-fall-next-day-rise_1d
data: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC as XRPUSD, ATOMUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, NEARUSD, LTCUSD, AAVEUSD, ADAUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3469 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5821 | above 0 | no |
| Lowest Sharpe, one window left out | 0.1654 | above 0 | yes |
| Calmar | 0.09297 | above 0.75 | no |
| Trades per day | 0.3605 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.897 % |
| Yearly return | +6.1 % (over 7.02 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 5.05 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 170 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-02.b1_agitated-deep-fall-next-day-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
