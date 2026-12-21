---
backtest: 133-04.c3_broad-fall-continues_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4187 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.3 | above 0 | no |
| Lowest Sharpe, one window left out | -0.5395 | above 0 | no |
| Calmar | -0.2552 | above 0.75 | no |
| Trades per day | 0.2692 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.300 % |
| Yearly return | -24.4 % (over 10.58 years) |
| Days in a position | 72 % of the days of the regime |
| Mean daily return, on days in a position | -6.98 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 222 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-04.c3_broad-fall-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
