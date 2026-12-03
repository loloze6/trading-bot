---
backtest: 077-01.b1.b1.b2_largest-swing-scaled-rises-carry_1d
data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.29 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.957 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.946 | above 0 | yes |
| Calmar | 1.644 | above 0.75 | yes |
| Trades per day | 0.1516 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.692 % |
| Yearly return | +71.3 % (over 3.59 years) |
| Days in a position | 49 % of the days of the regime |
| Mean daily return, on days in a position | 36.74 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 126 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/077-01.b1.b1.b2_largest-swing-scaled-rises-carry_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
