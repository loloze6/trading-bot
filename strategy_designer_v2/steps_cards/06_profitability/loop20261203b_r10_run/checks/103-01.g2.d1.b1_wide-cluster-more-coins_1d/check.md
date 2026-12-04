---
backtest: 103-01.g2.d1.b1_wide-cluster-more-coins_1d
data: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM as BTCUSD, TRXUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, INJUSD, LTCUSD, ADAUSD, GRTUSD, AAVEUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.137 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.9582 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8797 | above 0 | yes |
| Calmar | 1.473 | above 0.75 | yes |
| Trades per day | 0.2303 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.145 % |
| Yearly return | +46.9 % (over 3.41 years) |
| Days in a position | 42 % of the days of the regime |
| Mean daily return, on days in a position | 30.54 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.b1_wide-cluster-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
