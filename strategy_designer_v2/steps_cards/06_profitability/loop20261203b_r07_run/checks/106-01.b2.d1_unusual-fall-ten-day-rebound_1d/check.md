---
backtest: 106-01.b2.d1_unusual-fall-ten-day-rebound_1d
data: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR as LTCUSD, ALGOUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, TRXUSD, INJUSD, ETHUSD, XMRUSD; 1d bars; windows research_2016, data use 2
regime: choppy agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9139 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.214 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6017 | above 0 | yes |
| Calmar | 0.841 | above 0.75 | yes |
| Trades per day | 0.1856 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 4.951 % |
| Yearly return | +59.5 % (over 3.32 years) |
| Days in a position | 93 % of the days of the regime |
| Mean daily return, on days in a position | 25.40 bps |
| Days of the regime | 8 % of the coins' days |
| Periods of the regime | 92 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.d1_unusual-fall-ten-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
