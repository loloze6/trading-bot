---
backtest: 133-03.b2_small-trade-sell-off-rebounds_1d
data: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL as BCHUSD, DOTUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, TRXUSD, AVAXUSD, XRPUSD, CRVUSD, NEARUSD, FILUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5866 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.07798 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4867 | above 0 | yes |
| Calmar | 0.2503 | above 0.75 | no |
| Trades per day | 0.1027 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.837 % |
| Yearly return | +8.4 % (over 9.27 years) |
| Days in a position | 19 % of the days of the regime |
| Mean daily return, on days in a position | 13.82 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 219 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-03.b2_small-trade-sell-off-rebounds_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
