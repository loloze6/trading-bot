---
backtest: 107-02.e1_calm-rise-five-day-continuation_1d
data: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH as XRPUSD, ATOMUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, LTCUSD, FILUSD, CRVUSD, TRXUSD, BCHUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.084 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3513 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8744 | above 0 | yes |
| Calmar | 1.578 | above 0.75 | yes |
| Trades per day | 0.2176 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.064 % |
| Yearly return | +61.4 % (over 3.29 years) |
| Days in a position | 83 % of the days of the regime |
| Mean daily return, on days in a position | 20.84 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.e1_calm-rise-five-day-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
