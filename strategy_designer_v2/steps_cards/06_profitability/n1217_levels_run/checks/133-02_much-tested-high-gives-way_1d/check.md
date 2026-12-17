---
backtest: 133-02_much-tested-high-gives-way_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4042 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.4909 | above 0 | no |
| Lowest Sharpe, one window left out | 0.3357 | above 0 | yes |
| Calmar | 0.2194 | above 0.75 | no |
| Trades per day | 0.04292 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.931 % |
| Yearly return | +5.8 % (over 10.58 years) |
| Days in a position | 16 % of the days of the regime |
| Mean daily return, on days in a position | 12.52 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 241 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-02_much-tested-high-gives-way_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
