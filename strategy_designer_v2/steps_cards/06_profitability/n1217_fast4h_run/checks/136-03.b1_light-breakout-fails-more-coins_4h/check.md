---
backtest: 136-03.b1_light-breakout-fails-more-coins_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.066 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.983 | above 0 | no |
| Lowest Sharpe, one window left out | -1.23 | above 0 | no |
| Calmar | -0.1228 | above 0.75 | no |
| Trades per day | 0.2446 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.293 % |
| Yearly return | -5.9 % (over 10.59 years) |
| Days in a position | 19 % of the days of the regime |
| Mean daily return, on days in a position | -8.44 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/136-03.b1_light-breakout-fails-more-coins_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
