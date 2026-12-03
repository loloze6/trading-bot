---
backtest: 103-01.g1.b2_range-multiple-three-day-lift_1d
data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7793 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4461 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.5221 | above 0 | yes |
| Calmar | 0.644 | above 0.75 | no |
| Trades per day | 0.4006 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.761 % |
| Yearly return | +31.8 % (over 3.59 years) |
| Days in a position | 71 % of the days of the regime |
| Mean daily return, on days in a position | 15.82 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 126 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.g1.b2_range-multiple-three-day-lift_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
