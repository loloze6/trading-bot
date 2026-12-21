---
backtest: 133-02.c1.g1_choppy-broad-rise-gives-back_1d
data: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH as LTCUSD, TRXUSD, XMRUSD, LDOUSD, GRTUSD, DOGEUSD, INJUSD, AVAXUSD, CRVUSD, AAVEUSD, NEARUSD, BCHUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6555 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.461 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8616 | above 0 | no |
| Calmar | -0.3191 | above 0.75 | no |
| Trades per day | 0.2677 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.064 % |
| Yearly return | -28.8 % (over 6.6 years) |
| Days in a position | 70 % of the days of the regime |
| Mean daily return, on days in a position | -10.05 bps |
| Days of the regime | 24 % of the coins' days |
| Periods of the regime | 236 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-02.c1.g1_choppy-broad-rise-gives-back_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
