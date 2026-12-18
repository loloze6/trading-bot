---
backtest: 133-03.c2_lone-rise-in-uptrend_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.002 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.03716 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7076 | above 0 | yes |
| Calmar | 0.788 | above 0.75 | yes |
| Trades per day | 0.1016 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.217 % |
| Yearly return | +22.9 % (over 6.82 years) |
| Days in a position | 58 % of the days of the regime |
| Mean daily return, on days in a position | 11.02 bps |
| Days of the regime | 32 % of the coins' days |
| Periods of the regime | 174 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-03.c2_lone-rise-in-uptrend_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
