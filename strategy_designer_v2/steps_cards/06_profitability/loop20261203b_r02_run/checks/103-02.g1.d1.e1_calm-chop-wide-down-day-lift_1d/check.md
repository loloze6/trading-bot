---
backtest: 103-02.g1.d1.e1_calm-chop-wide-down-day-lift_1d
data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1326 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2006 | above 0 | no |
| Lowest Sharpe, one window left out | -0.2251 | above 0 | no |
| Calmar | -0.1199 | above 0.75 | no |
| Trades per day | 0.254 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.941 % |
| Yearly return | -7.9 % (over 3.59 years) |
| Days in a position | 70 % of the days of the regime |
| Mean daily return, on days in a position | 2.90 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 126 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d1.e1_calm-chop-wide-down-day-lift_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
