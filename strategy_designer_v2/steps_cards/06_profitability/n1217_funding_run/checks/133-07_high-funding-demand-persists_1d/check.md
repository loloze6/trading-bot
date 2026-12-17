---
backtest: 133-07_high-funding-demand-persists_1d
data: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO as XRPUSD, NEARUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, XMRUSD, BCHUSD, ATOMUSD, LTCUSD, INJUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4157 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1222 | above 0 | no |
| Lowest Sharpe, one window left out | 0.2286 | above 0 | yes |
| Calmar | 0.1995 | above 0.75 | no |
| Trades per day | 0.2966 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.818 % |
| Yearly return | +8.8 % (over 5.95 years) |
| Days in a position | 100 % of the days of the regime |
| Mean daily return, on days in a position | 3.96 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 192 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-07_high-funding-demand-persists_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
