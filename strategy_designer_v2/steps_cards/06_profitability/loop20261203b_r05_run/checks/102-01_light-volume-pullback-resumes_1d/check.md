---
backtest: 102-01_light-volume-pullback-resumes_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.7647 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.298 | above 0 | no |
| Lowest Sharpe, one window left out | 0.4363 | above 0 | yes |
| Calmar | 0.4413 | above 0.75 | no |
| Trades per day | 0.2695 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.265 % |
| Yearly return | +26.9 % (over 3.83 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 13.27 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/102-01_light-volume-pullback-resumes_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
