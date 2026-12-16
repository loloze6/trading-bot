---
backtest: 133-03.e3_absorbed-down-volume-shift-rise_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7995 | above 0 | yes |
| Sharpe minus holding's Sharpe | -1.021 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5445 | above 0 | yes |
| Calmar | 0.7571 | above 0.75 | yes |
| Trades per day | 0.3208 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.060 % |
| Yearly return | +26.8 % (over 3.83 years) |
| Days in a position | 65 % of the days of the regime |
| Mean daily return, on days in a position | 13.32 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e3_absorbed-down-volume-shift-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
