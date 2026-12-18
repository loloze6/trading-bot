---
backtest: 133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d
data: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP as LTCUSD, ADAUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, TRXUSD, LDOUSD, ATOMUSD, DOTUSD, FILUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6408 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1029 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4287 | above 0 | yes |
| Calmar | 0.2624 | above 0.75 | no |
| Trades per day | 0.03906 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.392 % |
| Yearly return | +4.6 % (over 6.13 years) |
| Days in a position | 7 % of the days of the regime |
| Mean daily return, on days in a position | 17.63 bps |
| Days of the regime | 32 % of the coins' days |
| Periods of the regime | 160 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
