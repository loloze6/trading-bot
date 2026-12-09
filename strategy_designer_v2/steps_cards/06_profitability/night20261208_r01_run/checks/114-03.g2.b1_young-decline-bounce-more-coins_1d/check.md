---
backtest: 114-03.g2.b1_young-decline-bounce-more-coins_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: falling
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.01209 | above 0 | no |
| Sharpe minus holding's Sharpe | -0.2389 | above 0 | no |
| Lowest Sharpe, one window left out | -0.1345 | above 0 | no |
| Calmar | -0.07817 | above 0.75 | no |
| Trades per day | 0.2731 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 1.122 % |
| Yearly return | -2.5 % (over 6.4 years) |
| Days in a position | 99 % of the days of the regime |
| Mean daily return, on days in a position | -0.07 bps |
| Days of the regime | 41 % of the coins' days |
| Periods of the regime | 153 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g2.b1_young-decline-bounce-more-coins_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
