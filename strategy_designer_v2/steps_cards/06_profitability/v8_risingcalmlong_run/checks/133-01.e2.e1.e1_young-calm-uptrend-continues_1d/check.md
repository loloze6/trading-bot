---
backtest: 133-01.e2.e1.e1_young-calm-uptrend-continues_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.335 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2757 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.876 | above 0 | yes |
| Calmar | 1.798 | above 0.75 | yes |
| Trades per day | 0.03826 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.078 % |
| Yearly return | +84.9 % (over 2.66 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 31.85 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 71 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-01.e2.e1.e1_young-calm-uptrend-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
