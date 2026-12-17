---
backtest: 133-01.c1.d1.b2_lag-on-market-down-days_1d
data: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA as BCHUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, AVAXUSD, LTCUSD, DOTUSD, TRXUSD, LDOUSD, ADAUSD; 1d bars; windows research_2016, data use 2
regime: rising
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.322 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6985 | above 0 | no |
| Lowest Sharpe, one window left out | 0.1163 | above 0 | yes |
| Calmar | 0.1204 | above 0.75 | no |
| Trades per day | 0.1841 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.746 % |
| Yearly return | +3.6 % (over 7.04 years) |
| Days in a position | 34 % of the days of the regime |
| Mean daily return, on days in a position | 3.66 bps |
| Days of the regime | 29 % of the coins' days |
| Periods of the regime | 190 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-01.c1.d1.b2_lag-on-market-down-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
