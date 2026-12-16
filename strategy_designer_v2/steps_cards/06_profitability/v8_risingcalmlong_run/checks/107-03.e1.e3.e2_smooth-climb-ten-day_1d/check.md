---
backtest: 107-03.e1.e3.e2_smooth-climb-ten-day_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.38 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2459 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9978 | above 0 | yes |
| Calmar | 1.572 | above 0.75 | yes |
| Trades per day | 0.1845 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.920 % |
| Yearly return | +84.6 % (over 3.39 years) |
| Days in a position | 74 % of the days of the regime |
| Mean daily return, on days in a position | 28.48 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 92 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-03.e1.e3.e2_smooth-climb-ten-day_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
