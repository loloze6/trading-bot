---
backtest: 133-01.c1.d1_rising-market-lag-rebounds-next-day_1d
data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4037 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6168 | above 0 | no |
| Lowest Sharpe, one window left out | 0.207 | above 0 | yes |
| Calmar | 0.1401 | above 0.75 | no |
| Trades per day | 0.4459 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.248 % |
| Yearly return | +7.0 % (over 7.04 years) |
| Days in a position | 75 % of the days of the regime |
| Mean daily return, on days in a position | 3.53 bps |
| Days of the regime | 29 % of the coins' days |
| Periods of the regime | 190 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-01.c1.d1_rising-market-lag-rebounds-next-day_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
