---
backtest: 133-03.c2_laggard-lags-in-agitation_1d
data: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH as LTCUSD, NEARUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, ZECUSD, XRPUSD, ADAUSD, ALGOUSD, BTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.3153 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.247 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4374 | above 0 | no |
| Calmar | -0.1497 | above 0.75 | no |
| Trades per day | 0.02611 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.061 % |
| Yearly return | -8.1 % (over 7.12 years) |
| Days in a position | 9 % of the days of the regime |
| Mean daily return, on days in a position | -19.63 bps |
| Days of the regime | 34 % of the coins' days |
| Periods of the regime | 197 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/n1218_leaders_run/backtests/133-03.c2_laggard-lags-in-agitation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
