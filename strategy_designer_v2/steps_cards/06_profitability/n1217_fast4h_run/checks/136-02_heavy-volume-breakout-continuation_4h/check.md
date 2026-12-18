---
backtest: 136-02_heavy-volume-breakout-continuation_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: none named: every day
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.274 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.357 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.105 | above 0 | yes |
| Calmar | 0.7866 | above 0.75 | yes |
| Trades per day | 0.4355 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.875 % |
| Yearly return | +22.1 % (over 10.59 years) |
| Days in a position | 34 % of the days of the regime |
| Mean daily return, on days in a position | 17.37 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 270 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/136-02_heavy-volume-breakout-continuation_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
