---
backtest: 114-03.g2_young-decline-bounce-continues_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | 0.1148 | above 0 | yes |
| Sharpe minus holding's Sharpe | -0.1351 | above 0 | no |
| Lowest Sharpe, one window left out | -0.03437 | above 0 | no |
| Calmar | 0.02389 | above 0.75 | no |
| Trades per day | 0.2132 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 0.818 % |
| Yearly return | +0.6 % (over 6.71 years) |
| Days in a position | 98 % of the days of the regime |
| Mean daily return, on days in a position | 0.50 bps |
| Days of the regime | 42 % of the coins' days |
| Periods of the regime | 184 |

- Decided by: failed: Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g2_young-decline-bounce-continues_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
