---
backtest: 134-01.b1_agitated-market-fall-rebounds_1d
data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3005 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.5792 | above 0 | no |
| Lowest Sharpe, one window left out | 0.04473 | above 0 | yes |
| Calmar | 0.08038 | above 0.75 | no |
| Trades per day | 0.3749 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.337 % |
| Yearly return | +4.5 % (over 6.13 years) |
| Days in a position | 65 % of the days of the regime |
| Mean daily return, on days in a position | 3.24 bps |
| Days of the regime | 33 % of the coins' days |
| Periods of the regime | 158 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_market_run/backtests/134-01.b1_agitated-market-fall-rebounds_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
