---
backtest: 133-04_unpriced-yield-fall-catchup-rise_1d
data: BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC as BTCUSD, ATOMUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, FILUSD, NEARUSD, CRVUSD, AAVEUSD, LTCUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8722 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.03901 | above 0 | no |
| Lowest Sharpe, one window left out | 0.7686 | above 0 | yes |
| Calmar | 0.5831 | above 0.75 | no |
| Trades per day | 0.05371 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.467 % |
| Yearly return | +22.7 % (over 10.26 years) |
| Days in a position | 47 % of the days of the regime |
| Mean daily return, on days in a position | 14.24 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 243 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-04_unpriced-yield-fall-catchup-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
