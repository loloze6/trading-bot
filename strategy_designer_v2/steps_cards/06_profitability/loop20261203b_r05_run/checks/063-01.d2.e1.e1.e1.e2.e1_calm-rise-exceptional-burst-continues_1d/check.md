---
backtest: 063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.9662 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.09647 | above 0 | no |
| Lowest Sharpe, one window left out | 0.6396 | above 0 | yes |
| Calmar | 0.6788 | above 0.75 | no |
| Trades per day | 0.1331 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.356 % |
| Yearly return | +39.1 % (over 3.83 years) |
| Days in a position | 55 % of the days of the regime |
| Mean daily return, on days in a position | 21.85 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
