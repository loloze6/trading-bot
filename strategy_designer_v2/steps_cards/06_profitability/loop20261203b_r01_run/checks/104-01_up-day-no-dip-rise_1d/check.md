---
backtest: 104-01_up-day-no-dip-rise_1d
data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9043 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1853 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6319 | above 0 | yes |
| Calmar | 1.004 | above 0.75 | yes |
| Trades per day | 0.4182 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.569 % |
| Yearly return | +52.3 % (over 3.5 years) |
| Days in a position | 84 % of the days of the regime |
| Mean daily return, on days in a position | 20.19 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 103 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/104-01_up-day-no-dip-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
