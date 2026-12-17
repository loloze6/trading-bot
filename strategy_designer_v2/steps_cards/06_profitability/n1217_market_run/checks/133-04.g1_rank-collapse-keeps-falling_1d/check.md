---
backtest: 133-04.g1_rank-collapse-keeps-falling_1d
data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4746 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.258 | above 0 | no |
| Lowest Sharpe, one window left out | -0.6083 | above 0 | no |
| Calmar | -0.112 | above 0.75 | no |
| Trades per day | 0.06697 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.527 % |
| Yearly return | -5.2 % (over 10.58 years) |
| Days in a position | 17 % of the days of the regime |
| Mean daily return, on days in a position | -7.83 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 242 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-04.g1_rank-collapse-keeps-falling_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
