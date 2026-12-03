---
backtest: 063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9355 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1272 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6447 | above 0 | yes |
| Calmar | 0.761 | above 0.75 | yes |
| Trades per day | 0.4138 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.939 % |
| Yearly return | +44.5 % (over 3.83 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 14.98 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: failed: Sharpe minus holding's Sharpe
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
