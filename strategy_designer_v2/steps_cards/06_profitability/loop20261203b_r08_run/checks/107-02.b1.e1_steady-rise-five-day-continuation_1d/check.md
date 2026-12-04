---
backtest: 107-02.b1.e1_steady-rise-five-day-continuation_1d
data: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH as XRPUSD, ATOMUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, LTCUSD, FILUSD, CRVUSD, TRXUSD, BCHUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.453 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.7197 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.233 | above 0 | yes |
| Calmar | 3.98 | above 0.75 | yes |
| Trades per day | 0.05991 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.658 % |
| Yearly return | +86.9 % (over 3.29 years) |
| Days in a position | 24 % of the days of the regime |
| Mean daily return, on days in a position | 82.98 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.b1.e1_steady-rise-five-day-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
