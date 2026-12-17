---
backtest: 134-01.b2_market-fall-rebound-wider-coins_1d
data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.08608 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6976 | above 0 | no |
| Lowest Sharpe, one window left out | -0.05451 | above 0 | no |
| Calmar | -0.0297 | above 0.75 | no |
| Trades per day | 0.3839 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.580 % |
| Yearly return | -2.0 % (over 10.58 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | 1.07 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 242 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_market_run/backtests/134-01.b2_market-fall-rebound-wider-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
