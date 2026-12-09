---
backtest: 114-03.g2.b2_young-decline-bounce-five-days_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.3583 | above 0 | yes |
| Sharpe minus holding's Sharpe | 0.1315 | above 0 | yes |
| Lowest Sharpe, one window left out | 0.1559 | above 0 | yes |
| Calmar | 0.1254 | above 0.75 | no |
| Trades per day | 0.1863 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.861 % |
| Yearly return | +6.7 % (over 6.4 years) |
| Days in a position | 58 % of the days of the regime |
| Mean daily return, on days in a position | 6.05 bps |
| Days of the regime | 41 % of the coins' days |
| Periods of the regime | 153 |

- Decided by: failed: Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g2.b2_young-decline-bounce-five-days_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
