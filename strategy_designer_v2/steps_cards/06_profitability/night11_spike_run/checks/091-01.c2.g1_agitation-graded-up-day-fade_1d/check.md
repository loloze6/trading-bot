---
backtest: 091-01.c2.g1_agitation-graded-up-day-fade_1d
data: XRP, TRX, XMR, INJ, FIL, DOGE, AAVE, BCH, DOT, GRT, AVAX, LTC as XRPUSD, TRXUSD, XMRUSD, INJUSD, FILUSD, DOGEUSD, AAVEUSD, BCHUSD, DOTUSD, GRTUSD, AVAXUSD, LTCUSD; 1d bars; windows research_2016, data use 2
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1991 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5826 | above 0 | no |
| Mean daily return, on days in a position | 0.0004401 | at least 0.0005 | no |
| Lowest Sharpe, one window left out | 0.1177 | above 0 | yes |
| Calmar | 0.09289 | above 0.75 | no |
| Trades per day | 0.02986 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.320 % |
| Yearly return | +1.0 % (over 9.92 years) |
| Days in a position | 8 % of the coins' days |

- Decided by: failed: Sharpe minus holding's Sharpe; Mean daily return, on days in a position; Calmar
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c2.g1_agitation-graded-up-day-fade_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
