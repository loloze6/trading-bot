---
backtest: 058-03.b1.d1_calm-rise-moderate-stretch_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.09687 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.16 | above 0 | no |
| Lowest Sharpe, one window left out | -0.3222 | above 0 | no |
| Calmar | -0.1688 | above 0.75 | no |
| Trades per day | 0.2814 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.174 % |
| Yearly return | -12.2 % (over 3.83 years) |
| Days in a position | 71 % of the days of the regime |
| Mean daily return, on days in a position | -1.54 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/058-03.b1.d1_calm-rise-moderate-stretch_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
