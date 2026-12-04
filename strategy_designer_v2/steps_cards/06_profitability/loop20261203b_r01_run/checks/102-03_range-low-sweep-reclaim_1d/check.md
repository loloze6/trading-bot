---
backtest: 102-03_range-low-sweep-reclaim_1d
data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1655 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.255 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3306 | above 0 | no |
| Calmar | -0.1548 | above 0.75 | no |
| Trades per day | 0.0497 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.870 % |
| Yearly return | -4.0 % (over 3.5 years) |
| Days in a position | 11 % of the days of the regime |
| Mean daily return, on days in a position | -6.87 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 103 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/102-03_range-low-sweep-reclaim_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
