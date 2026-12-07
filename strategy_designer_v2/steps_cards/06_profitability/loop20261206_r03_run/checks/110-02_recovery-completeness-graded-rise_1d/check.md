---
backtest: 110-02_recovery-completeness-graded-rise_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7339 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.3085 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.471 | above 0 | yes |
| Calmar | 0.734 | above 0.75 | no |
| Trades per day | 0.0136 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.418 % |
| Yearly return | +5.7 % (over 4.78 years) |
| Days in a position | 4 % of the days of the regime |
| Mean daily return, on days in a position | 35.78 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/110-02_recovery-completeness-graded-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
