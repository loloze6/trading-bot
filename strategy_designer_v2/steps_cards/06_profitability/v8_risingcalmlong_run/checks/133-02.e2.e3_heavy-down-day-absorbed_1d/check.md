---
backtest: 133-02.e2.e3_heavy-down-day-absorbed_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.603 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2173 | above 0 | no |
| Lowest Sharpe, one window left out | 1.313 | above 0 | yes |
| Calmar | 2.988 | above 0.75 | yes |
| Trades per day | 0.4919 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.360 % |
| Yearly return | +86.3 % (over 3.83 years) |
| Days in a position | 86 % of the days of the regime |
| Mean daily return, on days in a position | 22.94 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-02.e2.e3_heavy-down-day-absorbed_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
