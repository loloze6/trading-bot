---
backtest: 133-03.g1.g4.g2_choppy-night-move-day-reversal_1h
data: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX as LTCUSD, ADAUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, ATOMUSD, NEARUSD, GRTUSD, XRPUSD, TRXUSD; 1h bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1798 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3238 | above 0 | no |
| Lowest Sharpe, one window left out | 0.04587 | above 0 | yes |
| Calmar | -0.01569 | above 0.75 | no |
| Trades per day | 2.261 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.164 % |
| Yearly return | -1.1 % (over 7.19 years) |
| Days in a position | 91 % of the days of the regime |
| Mean daily return, on days in a position | 2.24 bps |
| Days of the regime | 28 % of the coins' days |
| Periods of the regime | 277 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03.g1.g4.g2_choppy-night-move-day-reversal_1h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
