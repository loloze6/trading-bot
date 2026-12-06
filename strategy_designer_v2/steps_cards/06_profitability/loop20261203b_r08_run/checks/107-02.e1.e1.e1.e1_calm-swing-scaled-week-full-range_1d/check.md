---
backtest: 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d
data: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH as XRPUSD, ATOMUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, LTCUSD, FILUSD, CRVUSD, TRXUSD, BCHUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.169 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4362 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9638 | above 0 | yes |
| Calmar | 1.883 | above 0.75 | yes |
| Trades per day | 0.2149 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.069 % |
| Yearly return | +69.8 % (over 3.29 years) |
| Days in a position | 83 % of the days of the regime |
| Mean daily return, on days in a position | 22.66 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 95 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
