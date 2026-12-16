---
backtest: 133-03.e2.e1.e2_volume-weighted-up-day-lean_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.815 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.006044 | above 0 | no |
| Lowest Sharpe, one window left out | 1.555 | above 0 | yes |
| Calmar | 2.521 | above 0.75 | yes |
| Trades per day | 0.1732 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.157 % |
| Yearly return | +148.8 % (over 3.83 years) |
| Days in a position | 69 % of the days of the regime |
| Mean daily return, on days in a position | 43.63 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2.e1.e2_volume-weighted-up-day-lean_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
