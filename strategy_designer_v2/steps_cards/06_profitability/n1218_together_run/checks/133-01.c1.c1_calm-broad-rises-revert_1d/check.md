---
backtest: 133-01.c1.c1_calm-broad-rises-revert_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.5592 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.7473 | above 0 | no |
| Lowest Sharpe, one window left out | -0.7384 | above 0 | no |
| Calmar | -0.2503 | above 0.75 | no |
| Trades per day | 0.2663 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.758 % |
| Yearly return | -21.7 % (over 7.18 years) |
| Days in a position | 73 % of the days of the regime |
| Mean daily return, on days in a position | -7.06 bps |
| Days of the regime | 49 % of the coins' days |
| Periods of the regime | 179 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-01.c1.c1_calm-broad-rises-revert_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
