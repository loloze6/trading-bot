---
backtest: 107-02.e2.e2.e1.e1_quiet-swing-month-rise_1d
data: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ as XRPUSD, ATOMUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, BTCUSD, BCHUSD, AVAXUSD, LDOUSD, INJUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.682 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.548 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.353 | above 0 | yes |
| Calmar | 2.07 | above 0.75 | yes |
| Trades per day | 0.03148 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.270 % |
| Yearly return | +46.0 % (over 3.39 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 11.65 bps |
| Days of the regime | 12 % of the coins' days |
| Periods of the regime | 92 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-02.e2.e2.e1.e1_quiet-swing-month-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
