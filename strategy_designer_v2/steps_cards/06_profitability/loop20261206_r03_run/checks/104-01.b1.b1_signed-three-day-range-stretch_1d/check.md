---
backtest: 104-01.b1.b1_signed-three-day-range-stretch_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.169 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.7438 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.7992 | above 0 | yes |
| Calmar | 1.052 | above 0.75 | yes |
| Trades per day | 0.2876 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.675 % |
| Yearly return | +38.2 % (over 4.78 years) |
| Days in a position | 81 % of the days of the regime |
| Mean daily return, on days in a position | 12.58 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/104-01.b1.b1_signed-three-day-range-stretch_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
