---
backtest: 133-04.c1_lone-fall-rebounds-falling_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.06392 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2738 | above 0 | no |
| Lowest Sharpe, one window left out | -0.07171 | above 0 | no |
| Calmar | 0.009403 | above 0.75 | no |
| Trades per day | 0.1022 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.452 % |
| Yearly return | +0.2 % (over 6.43 years) |
| Days in a position | 33 % of the days of the regime |
| Mean daily return, on days in a position | 0.46 bps |
| Days of the regime | 44 % of the coins' days |
| Periods of the regime | 193 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-04.c1_lone-fall-rebounds-falling_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
