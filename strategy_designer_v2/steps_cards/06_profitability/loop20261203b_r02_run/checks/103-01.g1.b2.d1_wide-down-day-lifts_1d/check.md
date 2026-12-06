---
backtest: 103-01.g1.b2.d1_wide-down-day-lifts_1d
data: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV as BCHUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ETHUSD, DOTUSD, XRPUSD, XMRUSD, ALGOUSD, CRVUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4632 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1299 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.2318 | above 0 | yes |
| Calmar | 0.2274 | above 0.75 | no |
| Trades per day | 0.5077 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.550 % |
| Yearly return | +11.6 % (over 3.59 years) |
| Days in a position | 84 % of the days of the regime |
| Mean daily return, on days in a position | 7.33 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 126 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.g1.b2.d1_wide-down-day-lifts_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
