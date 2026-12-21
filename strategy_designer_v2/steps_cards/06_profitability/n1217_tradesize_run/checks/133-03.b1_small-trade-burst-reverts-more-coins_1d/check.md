---
backtest: 133-03.b1_small-trade-burst-reverts-more-coins_1d
data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.8068 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.471 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8662 | above 0 | no |
| Calmar | -0.2807 | above 0.75 | no |
| Trades per day | 0.1768 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.625 % |
| Yearly return | -26.7 % (over 9.27 years) |
| Days in a position | 31 % of the days of the regime |
| Mean daily return, on days in a position | -21.80 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 219 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-03.b1_small-trade-burst-reverts-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
