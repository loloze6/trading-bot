---
backtest: 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.465 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4023 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.08 | above 0 | yes |
| Calmar | 2.186 | above 0.75 | yes |
| Trades per day | 0.312 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.179 % |
| Yearly return | +102.5 % (over 3.83 years) |
| Days in a position | 92 % of the days of the regime |
| Mean daily return, on days in a position | 26.41 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
