---
backtest: 110-02.e2_decisive-new-high-short-follow_1d
data: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH as BTCUSD, ALGOUSD, ZECUSD, CRVUSD, FILUSD, DOGEUSD, LTCUSD, LDOUSD, GRTUSD, BCHUSD, XRPUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: rising calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.4917 | above 0 | yes |
| Sharpe minus holding's Sharpe | -1.131 | above 0 | no |
| Lowest Sharpe, one window left out | 0.3435 | above 0 | yes |
| Calmar | 0.202 | above 0.75 | no |
| Trades per day | 0.05102 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.627 % |
| Yearly return | +10.6 % (over 3.79 years) |
| Days in a position | 24 % of the days of the regime |
| Mean daily return, on days in a position | 17.75 bps |
| Days of the regime | 11 % of the coins' days |
| Periods of the regime | 115 |

- Decided by: failed: Sharpe minus holding's Sharpe; Calmar
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-02.e2_decisive-new-high-short-follow_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
