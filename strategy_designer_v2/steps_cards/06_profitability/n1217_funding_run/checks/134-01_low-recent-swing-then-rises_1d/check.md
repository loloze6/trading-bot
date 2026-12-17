---
backtest: 134-01_low-recent-swing-then-rises_1d
data: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO as XRPUSD, NEARUSD, ZECUSD, AAVEUSD, FILUSD, DOGEUSD, XMRUSD, BCHUSD, ATOMUSD, LTCUSD, INJUSD, ALGOUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4139 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.202 | above 0 | no |
| Lowest Sharpe, one window left out | -0.5332 | above 0 | no |
| Calmar | -0.1136 | above 0.75 | no |
| Trades per day | 0.05532 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.700 % |
| Yearly return | -6.3 % (over 9.92 years) |
| Days in a position | 94 % of the days of the regime |
| Mean daily return, on days in a position | -1.62 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 193 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/134-01_low-recent-swing-then-rises_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
