---
backtest: 103-01.d1_scaled-sharp-drop-three-day-rebound_1d
data: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC as XRPUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, ZECUSD, BTCUSD, AAVEUSD, ATOMUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9958 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.09375 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7826 | above 0 | yes |
| Calmar | 0.7288 | above 0.75 | no |
| Trades per day | 0.4154 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.561 % |
| Yearly return | +44.5 % (over 3.5 years) |
| Days in a position | 77 % of the days of the regime |
| Mean daily return, on days in a position | 17.25 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 103 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/103-01.d1_scaled-sharp-drop-three-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
