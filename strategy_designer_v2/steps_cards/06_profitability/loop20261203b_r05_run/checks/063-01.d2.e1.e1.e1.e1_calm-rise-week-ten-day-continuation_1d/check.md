---
backtest: 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.161 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.09837 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.8535 | above 0 | yes |
| Calmar | 1.029 | above 0.75 | yes |
| Trades per day | 0.3157 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.929 % |
| Yearly return | +62.8 % (over 3.83 years) |
| Days in a position | 96 % of the days of the regime |
| Mean daily return, on days in a position | 18.56 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
