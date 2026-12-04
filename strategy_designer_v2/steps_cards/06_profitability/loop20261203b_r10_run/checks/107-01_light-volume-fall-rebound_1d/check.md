---
backtest: 107-01_light-volume-fall-rebound_1d
data: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM as BTCUSD, TRXUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, INJUSD, LTCUSD, ADAUSD, GRTUSD, AAVEUSD, ATOMUSD; 1d bars; windows research_2016, data use 2
regime: choppy calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1728 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.3513 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3762 | above 0 | no |
| Calmar | -0.2107 | above 0.75 | no |
| Trades per day | 0.2115 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.941 % |
| Yearly return | -12.4 % (over 3.41 years) |
| Days in a position | 50 % of the days of the regime |
| Mean daily return, on days in a position | -3.53 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 109 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/107-01_light-volume-fall-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
