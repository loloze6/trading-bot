---
backtest: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d
data: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM as BTCUSD, TRXUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, INJUSD, LTCUSD, ADAUSD, GRTUSD, AAVEUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6049 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4265 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.377 | above 0 | yes |
| Calmar | 0.4534 | above 0.75 | no |
| Trades per day | 0.4345 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.508 % |
| Yearly return | +19.5 % (over 3.41 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 11.69 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
