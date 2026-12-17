---
backtest: 133-06.c2_squeeze-rise-in-falling-markets_1d
data: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO as XRPUSD, NEARUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, XMRUSD, BCHUSD, ATOMUSD, LTCUSD, INJUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2885 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.3974 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4611 | above 0 | no |
| Calmar | -0.1849 | above 0.75 | no |
| Trades per day | 0.2065 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.009 % |
| Yearly return | -7.2 % (over 4.81 years) |
| Days in a position | 49 % of the days of the regime |
| Mean daily return, on days in a position | -3.10 bps |
| Days of the regime | 46 % of the coins' days |
| Periods of the regime | 178 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-06.c2_squeeze-rise-in-falling-markets_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
