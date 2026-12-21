---
backtest: 133-02.g2.g2_small-trade-rise-continues_1d
data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6689 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.004309 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.417 | above 0 | yes |
| Calmar | 0.3936 | above 0.75 | no |
| Trades per day | 0.1364 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.108 % |
| Yearly return | +21.3 % (over 9.27 years) |
| Days in a position | 74 % of the days of the regime |
| Mean daily return, on days in a position | 10.02 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 219 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02.g2.g2_small-trade-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
