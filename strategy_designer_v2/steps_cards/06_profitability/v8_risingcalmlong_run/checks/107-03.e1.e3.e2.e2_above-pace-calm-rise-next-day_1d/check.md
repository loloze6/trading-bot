---
backtest: 107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.504 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.6298 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2268 | above 0 | yes |
| Calmar | 0.2783 | above 0.75 | no |
| Trades per day | 0.1105 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.650 % |
| Yearly return | +11.5 % (over 3.39 years) |
| Days in a position | 23 % of the days of the regime |
| Mean daily return, on days in a position | 19.12 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 92 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
