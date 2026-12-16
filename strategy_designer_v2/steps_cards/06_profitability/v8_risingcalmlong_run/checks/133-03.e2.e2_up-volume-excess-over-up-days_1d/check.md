---
backtest: 133-03.e2.e2_up-volume-excess-over-up-days_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.121 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3004 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.884 | above 0 | yes |
| Calmar | 4.658 | above 0.75 | yes |
| Trades per day | 0.2094 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.833 % |
| Yearly return | +173.8 % (over 3.83 years) |
| Days in a position | 72 % of the days of the regime |
| Mean daily return, on days in a position | 43.49 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2.e2_up-volume-excess-over-up-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
