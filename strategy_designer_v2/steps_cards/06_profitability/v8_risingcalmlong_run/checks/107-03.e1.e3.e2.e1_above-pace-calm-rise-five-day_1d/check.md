---
backtest: 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.921 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.09989 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.696 | above 0 | yes |
| Calmar | 3.555 | above 0.75 | yes |
| Trades per day | 0.2406 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.932 % |
| Yearly return | +151.2 % (over 3.83 years) |
| Days in a position | 65 % of the days of the regime |
| Mean daily return, on days in a position | 45.08 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
