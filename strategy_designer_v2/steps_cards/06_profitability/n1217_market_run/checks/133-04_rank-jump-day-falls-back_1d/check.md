---
backtest: 133-04_rank-jump-day-falls-back_1d
data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.748 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.532 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8547 | above 0 | no |
| Calmar | -0.2965 | above 0.75 | no |
| Trades per day | 0.4381 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.924 % |
| Yearly return | -29.2 % (over 10.58 years) |
| Days in a position | 88 % of the days of the regime |
| Mean daily return, on days in a position | -8.52 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 242 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-04_rank-jump-day-falls-back_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
