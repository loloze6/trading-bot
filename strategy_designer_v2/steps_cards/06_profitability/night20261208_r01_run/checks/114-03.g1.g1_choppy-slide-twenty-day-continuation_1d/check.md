---
backtest: 114-03.g1.g1_choppy-slide-twenty-day-continuation_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.5571 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.452 | above 0 | no |
| Lowest Sharpe, one window left out | -0.6555 | above 0 | no |
| Calmar | -0.2928 | above 0.75 | no |
| Trades per day | 0.2048 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.075 % |
| Yearly return | -26.8 % (over 7.31 years) |
| Days in a position | 59 % of the days of the regime |
| Mean daily return, on days in a position | -10.26 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g1.g1_choppy-slide-twenty-day-continuation_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
