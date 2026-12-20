---
backtest: 140-01.b1.d1_heavy-up-bar-rising-market_4h
data: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ as LTCUSD, ADAUSD, ZECUSD, AAVEUSD, GRTUSD, DOGEUSD, DOTUSD, ATOMUSD, BCHUSD, XRPUSD, BTCUSD, INJUSD; 4h bars; windows research_2016, data use 2
regime: rising
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.147 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.0179 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9904 | above 0 | yes |
| Calmar | 1.072 | above 0.75 | yes |
| Trades per day | 0.6597 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.690 % |
| Yearly return | +37.5 % (over 7.79 years) |
| Days in a position | 57 % of the days of the regime |
| Mean daily return, on days in a position | 17.83 bps |
| Days of the regime | 30 % of the coins' days |
| Periods of the regime | 203 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/140-01.b1.d1_heavy-up-bar-rising-market_4h`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
