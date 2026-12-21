---
backtest: 133-02.g2.g1_rising-crowd-burst-rise-continues_1d
data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.324 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.8599 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.098 | above 0 | yes |
| Calmar | 1.459 | above 0.75 | yes |
| Trades per day | 0.08621 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.136 % |
| Yearly return | +59.1 % (over 5.87 years) |
| Days in a position | 45 % of the days of the regime |
| Mean daily return, on days in a position | 32.61 bps |
| Days of the regime | 27 % of the coins' days |
| Periods of the regime | 174 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02.g2.g1_rising-crowd-burst-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
