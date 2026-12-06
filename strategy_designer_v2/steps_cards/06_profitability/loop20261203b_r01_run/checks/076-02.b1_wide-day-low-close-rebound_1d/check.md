---
backtest: 076-02.b1_wide-day-low-close-rebound_1d
data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.296 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.2063 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.044 | above 0 | yes |
| Calmar | 1.113 | above 0.75 | yes |
| Trades per day | 0.1702 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.809 % |
| Yearly return | +47.6 % (over 3.5 years) |
| Days in a position | 34 % of the days of the regime |
| Mean daily return, on days in a position | 36.55 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 103 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/076-02.b1_wide-day-low-close-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
