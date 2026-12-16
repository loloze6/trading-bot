---
backtest: 133-01_up-day-volume-share-rise_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.182 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3618 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.923 | above 0 | yes |
| Calmar | 5.187 | above 0.75 | yes |
| Trades per day | 0.2715 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.131 % |
| Yearly return | +210.4 % (over 3.83 years) |
| Days in a position | 66 % of the days of the regime |
| Mean daily return, on days in a position | 54.01 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-01_up-day-volume-share-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
