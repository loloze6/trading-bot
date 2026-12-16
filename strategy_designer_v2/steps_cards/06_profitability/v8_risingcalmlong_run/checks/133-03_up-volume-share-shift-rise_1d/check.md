---
backtest: 133-03_up-volume-share-shift-rise_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.304 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4835 | above 0 | yes |
| Lowest Sharpe, one window left out | 2.12 | above 0 | yes |
| Calmar | 4.604 | above 0.75 | yes |
| Trades per day | 0.2669 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.413 % |
| Yearly return | +161.7 % (over 3.83 years) |
| Days in a position | 57 % of the days of the regime |
| Mean daily return, on days in a position | 51.38 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03_up-volume-share-shift-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
