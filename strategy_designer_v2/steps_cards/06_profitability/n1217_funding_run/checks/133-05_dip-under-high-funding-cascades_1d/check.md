---
backtest: 133-05_dip-under-high-funding-cascades_1d
data: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO as XRPUSD, NEARUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, XMRUSD, BCHUSD, ATOMUSD, LTCUSD, INJUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.6627 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.201 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8249 | above 0 | no |
| Calmar | -0.1819 | above 0.75 | no |
| Trades per day | 0.1627 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.365 % |
| Yearly return | -4.7 % (over 5.95 years) |
| Days in a position | 38 % of the days of the regime |
| Mean daily return, on days in a position | -3.35 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 192 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-05_dip-under-high-funding-cascades_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
