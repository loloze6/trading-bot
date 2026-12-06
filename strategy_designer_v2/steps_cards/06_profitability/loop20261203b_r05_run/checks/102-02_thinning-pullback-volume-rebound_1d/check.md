---
backtest: 102-02_thinning-pullback-volume-rebound_1d
data: BTC, DOT, XMR, AAVE, GRT, DOGE, XRP, ATOM, ZEC, TRX, ALGO, ETH as BTCUSD, DOTUSD, XMRUSD, AAVEUSD, GRTUSD, DOGEUSD, XRPUSD, ATOMUSD, ZECUSD, TRXUSD, ALGOUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.8189 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.2437 | above 0 | no |
| Lowest Sharpe, one window left out | 0.5271 | above 0 | yes |
| Calmar | 0.4809 | above 0.75 | no |
| Trades per day | 0.2881 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.256 % |
| Yearly return | +29.8 % (over 3.83 years) |
| Days in a position | 68 % of the days of the regime |
| Mean daily return, on days in a position | 14.27 bps |
| Days of the regime | 13 % of the coins' days |
| Periods of the regime | 93 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/102-02_thinning-pullback-volume-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
