---
backtest: 133-03.b1.b2.g1_calm-broken-low-continuation_1d
data: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX as LTCUSD, ALGOUSD, XMRUSD, CRVUSD, FILUSD, DOGEUSD, ETHUSD, XRPUSD, ATOMUSD, GRTUSD, LDOUSD, AVAXUSD; 1d bars; windows research_2016, data use 2
regime: calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.112 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.8099 | above 0 | no |
| Lowest Sharpe, one window left out | -0.286 | above 0 | no |
| Calmar | -0.137 | above 0.75 | no |
| Trades per day | 0.1704 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.150 % |
| Yearly return | -12.2 % (over 7.84 years) |
| Days in a position | 76 % of the days of the regime |
| Mean daily return, on days in a position | -1.66 bps |
| Days of the regime | 49 % of the coins' days |
| Periods of the regime | 206 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1.b2.g1_calm-broken-low-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
