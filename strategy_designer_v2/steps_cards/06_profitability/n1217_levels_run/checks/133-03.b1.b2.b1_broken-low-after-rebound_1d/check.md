---
backtest: 133-03.b1.b2.b1_broken-low-after-rebound_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.08044 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.18 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2232 | above 0 | no |
| Calmar | -0.03714 | above 0.75 | no |
| Trades per day | 0.04441 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.658 % |
| Yearly return | -1.8 % (over 10.58 years) |
| Days in a position | 25 % of the days of the regime |
| Mean daily return, on days in a position | -1.09 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 251 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1.b2.b1_broken-low-after-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
