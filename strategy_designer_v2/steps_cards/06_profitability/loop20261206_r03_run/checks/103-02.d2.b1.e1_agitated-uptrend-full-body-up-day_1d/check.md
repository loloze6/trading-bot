---
backtest: 103-02.d2.b1.e1_agitated-uptrend-full-body-up-day_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8666 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4411 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.4974 | above 0 | yes |
| Calmar | 0.5709 | above 0.75 | no |
| Trades per day | 0.3017 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.382 % |
| Yearly return | +33.9 % (over 4.78 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 11.26 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-02.d2.b1.e1_agitated-uptrend-full-body-up-day_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
