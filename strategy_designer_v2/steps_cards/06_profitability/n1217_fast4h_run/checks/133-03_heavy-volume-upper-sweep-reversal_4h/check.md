---
backtest: 133-03_heavy-volume-upper-sweep-reversal_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -2.268 | above 0 | no |
| Sharpe minus holding's Sharpe | -3.185 | above 0 | no |
| Lowest Sharpe, one window left out | -2.503 | above 0 | no |
| Calmar | -0.3214 | above 0.75 | no |
| Trades per day | 0.7648 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.845 % |
| Yearly return | -31.6 % (over 10.59 years) |
| Days in a position | 54 % of the days of the regime |
| Mean daily return, on days in a position | -18.60 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-03_heavy-volume-upper-sweep-reversal_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
