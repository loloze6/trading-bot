---
backtest: 114-03_sharp-break-young-rebound_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.2568 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.5067 | above 0 | no |
| Lowest Sharpe, one window left out | -0.4661 | above 0 | no |
| Calmar | -0.1377 | above 0.75 | no |
| Trades per day | 0.09473 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.154 % |
| Yearly return | -7.8 % (over 6.71 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | -1.58 bps |
| Days of the regime | 42 % of the coins' days |
| Periods of the regime | 184 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03_sharp-break-young-rebound_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
