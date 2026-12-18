---
backtest: 133-03_laggard-keeps-lagging-rising-leaders_1d
data: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH as LTCUSD, NEARUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ZECUSD, XRPUSD, ADAUSD, ALGOUSD, BTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: none named: every day
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -1.024 | above 0 | no |
| Sharpe minus holding's Sharpe | -2.168 | above 0 | no |
| Lowest Sharpe, one window left out | -1.153 | above 0 | no |
| Calmar | -0.2873 | above 0.75 | no |
| Trades per day | 0.1283 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.487 % |
| Yearly return | -28.2 % (over 10.59 years) |
| Days in a position | 38 % of the days of the regime |
| Mean daily return, on days in a position | -20.74 bps |
| Days of the regime | 100 % of the coins' days |
| Periods of the regime | 280 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_leaders_run/backtests/133-03_laggard-keeps-lagging-rising-leaders_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
