---
backtest: 103-01.g1.b1_range-multiple-lift-more-coins_1d
data: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM as BTCUSD, TRXUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, INJUSD, LTCUSD, ADAUSD, GRTUSD, AAVEUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.5195 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.341 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.2338 | above 0 | yes |
| Calmar | 0.2539 | above 0.75 | no |
| Trades per day | 0.3699 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.321 % |
| Yearly return | +14.2 % (over 3.41 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 6.45 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g1.b1_range-multiple-lift-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
