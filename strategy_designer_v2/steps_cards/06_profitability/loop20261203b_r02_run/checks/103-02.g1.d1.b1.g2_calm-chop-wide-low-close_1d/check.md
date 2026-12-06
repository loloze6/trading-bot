---
backtest: 103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d
data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8364 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5032 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.5809 | above 0 | yes |
| Calmar | 0.86 | above 0.75 | yes |
| Trades per day | 0.4596 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.801 % |
| Yearly return | +36.1 % (over 3.59 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | 18.17 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 126 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
