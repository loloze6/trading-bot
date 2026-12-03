---
backtest: 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.586 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.5237 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.274 | above 0 | yes |
| Calmar | 2.266 | above 0.75 | yes |
| Trades per day | 0.2974 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.477 % |
| Yearly return | +89.7 % (over 3.83 years) |
| Days in a position | 67 % of the days of the regime |
| Mean daily return, on days in a position | 30.80 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
