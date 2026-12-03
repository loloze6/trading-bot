---
backtest: 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.326 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1001 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.9538 | above 0 | yes |
| Calmar | 1.067 | above 0.75 | yes |
| Trades per day | 0.1354 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.229 % |
| Yearly return | +60.5 % (over 3.78 years) |
| Days in a position | 95 % of the days of the regime |
| Mean daily return, on days in a position | 16.22 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 91 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
