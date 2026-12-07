---
backtest: 054-02.b1.b1_reclaim-rebound-after-deep-fall_1d
data: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP as LTCUSD, AVAXUSD, ZECUSD, LDOUSD, GRTUSD, DOGEUSD, ALGOUSD, AAVEUSD, ADAUSD, CRVUSD, BTCUSD, XRPUSD; 1d bars; windows research_2016, data use 2
regime: falling agitated
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.1889 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.7399 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4083 | above 0 | no |
| Calmar | -0.1757 | above 0.75 | no |
| Trades per day | 0.02891 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.722 % |
| Yearly return | -3.5 % (over 2.51 years) |
| Days in a position | 10 % of the days of the regime |
| Mean daily return, on days in a position | -6.87 bps |
| Days of the regime | 10 % of the coins' days |
| Periods of the regime | 87 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/054-02.b1.b1_reclaim-rebound-after-deep-fall_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
