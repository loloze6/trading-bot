---
backtest: 133-06.b2.b1.b3_crash-day-laggard-next-day-bounce_1d
data: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP as LTCUSD, ADAUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, TRXUSD, LDOUSD, ATOMUSD, DOTUSD, FILUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.805 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.116 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6517 | above 0 | yes |
| Calmar | 0.3797 | above 0.75 | no |
| Trades per day | 0.1799 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.082 % |
| Yearly return | +15.6 % (over 10.58 years) |
| Days in a position | 34 % of the days of the regime |
| Mean daily return, on days in a position | 13.39 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 242 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2.b1.b3_crash-day-laggard-next-day-bounce_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
