---
backtest: 110-03_recovery-overshoot-graded-rise_1d
data: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC as BCHUSD, ATOMUSD, ZECUSD, LDOUSD, FILUSD, DOGEUSD, NEARUSD, CRVUSD, ETHUSD, GRTUSD, AVAXUSD, BTCUSD; 1d bars; windows research_2016, data use 2
regime: rising agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.3365 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.7619 | above 0 | no |
| Lowest Sharpe, one window left out | -0.7338 | above 0 | no |
| Calmar | -0.1375 | above 0.75 | no |
| Trades per day | 0.000716 | at least 0.01 | no |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.099 % |
| Yearly return | -0.6 % (over 4.78 years) |
| Days in a position | 0 % of the days of the regime |
| Mean daily return, on days in a position | -40.42 bps |
| Days of the regime | 16 % of the coins' days |
| Periods of the regime | 102 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar; Trades per day
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/110-03_recovery-overshoot-graded-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
