---
backtest: 123-02.b1_calm-bear-weakness-continues_1d
data: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH as XRPUSD, ADAUSD, ZECUSD, INJUSD, FILUSD, DOGEUSD, BTCUSD, AVAXUSD, TRXUSD, BCHUSD, LTCUSD, ETHUSD; 1d bars; windows research_2016, data use 2
regime: falling calm
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.06182 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.03518 | above 0 | yes |
| Lowest Sharpe, one window left out | -0.1691 | above 0 | no |
| Calmar | -0.07837 | above 0.75 | no |
| Trades per day | 0.2577 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.249 % |
| Yearly return | -6.2 % (over 5.46 years) |
| Days in a position | 79 % of the days of the regime |
| Mean daily return, on days in a position | 0.92 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 160 |

- Decided by: failed: Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/123-02.b1_calm-bear-weakness-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
