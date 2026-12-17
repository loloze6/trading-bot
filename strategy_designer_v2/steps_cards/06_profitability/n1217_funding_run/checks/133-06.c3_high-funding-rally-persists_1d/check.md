---
backtest: 133-06.c3_high-funding-rally-persists_1d
data: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO as XRPUSD, NEARUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, XMRUSD, BCHUSD, ATOMUSD, LTCUSD, INJUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7897 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2518 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6212 | above 0 | yes |
| Calmar | 0.8667 | above 0.75 | yes |
| Trades per day | 0.01583 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.902 % |
| Yearly return | +12.9 % (over 5.95 years) |
| Days in a position | 6 % of the days of the regime |
| Mean daily return, on days in a position | 64.05 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 192 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-06.c3_high-funding-rally-persists_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
