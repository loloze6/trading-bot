---
backtest: 103-01.b2.b1_wide-day-rise-more-coins_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6234 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1979 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.3062 | above 0 | yes |
| Calmar | 0.4546 | above 0.75 | no |
| Trades per day | 0.3308 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.868 % |
| Yearly return | +17.2 % (over 4.78 years) |
| Days in a position | 61 % of the days of the regime |
| Mean daily return, on days in a position | 9.96 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-01.b2.b1_wide-day-rise-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
