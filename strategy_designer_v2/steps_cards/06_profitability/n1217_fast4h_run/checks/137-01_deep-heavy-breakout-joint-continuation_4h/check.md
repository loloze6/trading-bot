---
backtest: 137-01_deep-heavy-breakout-joint-continuation_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.6116 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.3058 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4338 | above 0 | yes |
| Calmar | 0.1705 | above 0.75 | no |
| Trades per day | 0.6254 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.196 % |
| Yearly return | +12.1 % (over 10.59 years) |
| Days in a position | 46 % of the days of the regime |
| Mean daily return, on days in a position | 8.30 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/137-01_deep-heavy-breakout-joint-continuation_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
