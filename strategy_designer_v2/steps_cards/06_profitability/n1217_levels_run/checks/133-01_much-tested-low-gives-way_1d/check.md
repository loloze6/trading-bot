---
backtest: 133-01_much-tested-low-gives-way_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.4764 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.372 | above 0 | no |
| Lowest Sharpe, one window left out | -0.5479 | above 0 | no |
| Calmar | -0.1468 | above 0.75 | no |
| Trades per day | 0.05488 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.069 % |
| Yearly return | -11.2 % (over 10.58 years) |
| Days in a position | 18 % of the days of the regime |
| Mean daily return, on days in a position | -15.09 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 241 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-01_much-tested-low-gives-way_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
