---
backtest: 137-01.b2_extreme-deep-heavy-breakout_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7346 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1828 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5651 | above 0 | yes |
| Calmar | 0.2305 | above 0.75 | no |
| Trades per day | 0.5401 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.154 % |
| Yearly return | +14.9 % (over 10.59 years) |
| Days in a position | 41 % of the days of the regime |
| Mean daily return, on days in a position | 10.77 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/137-01.b2_extreme-deep-heavy-breakout_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
