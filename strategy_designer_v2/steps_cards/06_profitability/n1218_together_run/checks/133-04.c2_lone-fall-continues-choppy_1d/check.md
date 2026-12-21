---
backtest: 133-04.c2_lone-fall-continues-choppy_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.7568 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.562 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8577 | above 0 | no |
| Calmar | -0.165 | above 0.75 | no |
| Trades per day | 0.111 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.533 % |
| Yearly return | -7.9 % (over 6.6 years) |
| Days in a position | 24 % of the days of the regime |
| Mean daily return, on days in a position | -8.86 bps |
| Days of the regime | 24 % of the coins' days |
| Periods of the regime | 236 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-04.c2_lone-fall-continues-choppy_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
