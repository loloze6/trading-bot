---
backtest: 107-03.e1.e3_very-smooth-climbers-lead_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 2.085 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4618 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.834 | above 0 | yes |
| Calmar | 4.857 | above 0.75 | yes |
| Trades per day | 0.2041 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.068 % |
| Yearly return | +187.0 % (over 3.79 years) |
| Days in a position | 58 % of the days of the regime |
| Mean daily return, on days in a position | 57.54 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 115 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-03.e1.e3_very-smooth-climbers-lead_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
