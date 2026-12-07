---
backtest: 110-01_lower-shadow-rebound-graded_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8739 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3228 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.6223 | above 0 | yes |
| Calmar | 0.8462 | above 0.75 | yes |
| Trades per day | 0.719 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.909 % |
| Yearly return | +28.7 % (over 2.51 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | 8.80 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 87 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/110-01_lower-shadow-rebound-graded_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
