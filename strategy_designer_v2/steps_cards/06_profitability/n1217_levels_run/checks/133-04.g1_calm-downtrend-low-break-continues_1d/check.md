---
backtest: 133-04.g1_calm-downtrend-low-break-continues_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.3887 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.4957 | above 0 | no |
| Lowest Sharpe, one window left out | -0.6712 | above 0 | no |
| Calmar | -0.2762 | above 0.75 | no |
| Trades per day | 0.4062 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.497 % |
| Yearly return | -26.0 % (over 5.34 years) |
| Days in a position | 92 % of the days of the regime |
| Mean daily return, on days in a position | -5.51 bps |
| Days of the regime | 28 % of the coins' days |
| Periods of the regime | 163 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-04.g1_calm-downtrend-low-break-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
