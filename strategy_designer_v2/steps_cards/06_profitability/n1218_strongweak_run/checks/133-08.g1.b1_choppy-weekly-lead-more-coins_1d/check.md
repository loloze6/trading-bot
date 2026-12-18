---
backtest: 133-08.g1.b1_choppy-weekly-lead-more-coins_1d
data: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP as LTCUSD, ADAUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, TRXUSD, LDOUSD, ATOMUSD, DOTUSD, FILUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2384 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2512 | above 0 | no |
| Lowest Sharpe, one window left out | 0.01403 | above 0 | yes |
| Calmar | 0.01065 | above 0.75 | no |
| Trades per day | 0.4187 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.360 % |
| Yearly return | +0.7 % (over 7.21 years) |
| Days in a position | 94 % of the days of the regime |
| Mean daily return, on days in a position | 3.13 bps |
| Days of the regime | 24 % of the coins' days |
| Periods of the regime | 259 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-08.g1.b1_choppy-weekly-lead-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
