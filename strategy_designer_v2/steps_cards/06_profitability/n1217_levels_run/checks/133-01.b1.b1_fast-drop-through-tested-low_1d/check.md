---
backtest: 133-01.b1.b1_fast-drop-through-tested-low_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.08872 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.4059 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3134 | above 0 | no |
| Calmar | -0.05645 | above 0.75 | no |
| Trades per day | 0.05913 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.799 % |
| Yearly return | -2.5 % (over 6.99 years) |
| Days in a position | 17 % of the days of the regime |
| Mean daily return, on days in a position | -2.25 bps |
| Days of the regime | 47 % of the coins' days |
| Periods of the regime | 225 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-01.b1.b1_fast-drop-through-tested-low_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
