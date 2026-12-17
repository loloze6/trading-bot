---
backtest: 133-03.g1.g4.g1_deep-night-fall-day-rebound_1h
data: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX as LTCUSD, ADAUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ATOMUSD, NEARUSD, GRTUSD, XRPUSD, TRXUSD; 1h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6717 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2683 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5255 | above 0 | yes |
| Calmar | 0.2678 | above 0.75 | no |
| Trades per day | 1.141 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.368 % |
| Yearly return | +15.1 % (over 10.58 years) |
| Days in a position | 76 % of the days of the regime |
| Mean daily return, on days in a position | 6.29 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 240 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03.g1.g4.g1_deep-night-fall-day-rebound_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
