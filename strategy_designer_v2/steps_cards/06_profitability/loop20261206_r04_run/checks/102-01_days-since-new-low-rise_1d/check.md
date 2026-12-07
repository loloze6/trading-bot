---
backtest: 102-01_days-since-new-low-rise_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.2817 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2694 | above 0 | no |
| Lowest Sharpe, one window left out | -0.01362 | above 0 | no |
| Calmar | 0.09047 | above 0.75 | no |
| Trades per day | 0.2353 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.798 % |
| Yearly return | +3.9 % (over 2.51 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 2.76 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 87 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/102-01_days-since-new-low-rise_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
