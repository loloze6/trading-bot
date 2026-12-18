---
backtest: 133-03_lone-rise-continues_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7065 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1748 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5253 | above 0 | yes |
| Calmar | 0.5746 | above 0.75 | no |
| Trades per day | 0.1127 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.114 % |
| Yearly return | +13.9 % (over 10.58 years) |
| Days in a position | 37 % of the days of the regime |
| Mean daily return, on days in a position | 11.04 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 222 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-03_lone-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
