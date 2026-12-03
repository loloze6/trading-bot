---
backtest: 061-01.d1.d1_rising-calm-big-day-follow-through_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 1.508 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.4453 | above 0 | yes |
| Lowest Sharpe, one window left out | 1.122 | above 0 | yes |
| Calmar | 2.4 | above 0.75 | yes |
| Trades per day | 0.3097 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 3.182 % |
| Yearly return | +108.0 % (over 3.83 years) |
| Days in a position | 92 % of the days of the regime |
| Mean daily return, on days in a position | 27.22 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: every measure passed
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/061-01.d1.d1_rising-calm-big-day-follow-through_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
