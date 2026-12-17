---
backtest: 133-01_high-funding-gap-then-falls_1d
data: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO as XRPUSD, NEARUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, XMRUSD, BCHUSD, ATOMUSD, LTCUSD, INJUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.008 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.546 | above 0 | no |
| Lowest Sharpe, one window left out | -1.123 | above 0 | no |
| Calmar | -0.3671 | above 0.75 | no |
| Trades per day | 0.1818 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.853 % |
| Yearly return | -34.4 % (over 5.95 years) |
| Days in a position | 71 % of the days of the regime |
| Mean daily return, on days in a position | -13.81 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 192 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-01_high-funding-gap-then-falls_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
