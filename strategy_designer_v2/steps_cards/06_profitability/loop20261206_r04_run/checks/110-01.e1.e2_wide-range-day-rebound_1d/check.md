---
backtest: 110-01.e1.e2_wide-range-day-rebound_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6117 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.06068 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.4035 | above 0 | yes |
| Calmar | 0.3931 | above 0.75 | no |
| Trades per day | 0.1954 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.672 % |
| Yearly return | +20.0 % (over 2.51 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 8.64 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 87 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/110-01.e1.e2_wide-range-day-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
