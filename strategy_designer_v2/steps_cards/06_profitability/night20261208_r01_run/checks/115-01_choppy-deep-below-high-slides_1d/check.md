---
backtest: 115-01_choppy-deep-below-high-slides_1d
data: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX as BTCUSD, DOTUSD, ZECUSD, INJUSD, GRTUSD, DOGEUSD, ADAUSD, BCHUSD, LTCUSD, XMRUSD, AVAXUSD, TRXUSD; 1d bars; windows research_2016, data use 2
regime: choppy
status: not profitable enough
---
| Measure | Value | Rule | Passed |
|---|---|---|---|
| Sharpe | -0.7448 | above 0 | no |
| Sharpe minus holding's Sharpe | -1.64 | above 0 | no |
| Lowest Sharpe, one window left out | -0.8731 | above 0 | no |
| Calmar | -0.3592 | above 0.75 | no |
| Trades per day | 0.2087 | at least 0.01 | yes |

| Informative measure | Value |
|---|---|
| Daily standard deviation | 2.287 % |
| Yearly return | -34.4 % (over 7.31 years) |
| Days in a position | 69 % of the days of the regime |
| Mean daily return, on days in a position | -12.92 bps |
| Days of the regime | 23 % of the coins' days |
| Periods of the regime | 282 |

- Decided by: failed: Sharpe; Sharpe minus holding's Sharpe; Lowest Sharpe, one window left out; Calmar
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/115-01_choppy-deep-below-high-slides_1d`
Rule: `steps_cards/06_profitability/helper/rule.yaml`
