---
backtest: 133-01.c2_calm-broad-week-falls-extend_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2985 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.4866 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4587 | above 0 | no |
| Calmar | -0.2028 | above 0.75 | no |
| Trades per day | 0.2001 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.051 % |
| Yearly return | -17.6 % (over 7.18 years) |
| Days in a position | 79 % of the days of the regime |
| Mean daily return, on days in a position | -4.08 bps |
| Days of the regime | 49 % of the coins' days |
| Periods of the regime | 179 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-01.c2_calm-broad-week-falls-extend_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
